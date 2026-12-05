using System;
using System.Collections.Generic;
using HarmonyLib;
using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using StardewModdingAPI;
using StardewModdingAPI.Events;
using StardewValley;
using StardewValley.Buildings;
using StardewValley.GameData.Buildings;
using StardewValley.Locations;
using StardewValley.Menus;

namespace BentleyPlayz.Arcade
{
    internal sealed class ModEntry : Mod
    {
        private const string BuildingId = "BentleyPlayz_Arcade";
        private const string ExteriorAsset = "Mods/BentleyPlayz.Arcade/ArcadeExterior";

        // --- Flashing sign overlay (patch 2) ---------------------------------------------
        // assets/ArcadeSignFrames.png = 5 transparent frames of 48x22 (sheet 240x22) holding only the
        // bulbs + letters. They are drawn over the sign that is ALSO baked into the exterior, at the
        // same sprite pixel (SignX, SignY). These MUST match SIGN_X/SIGN_Y/SIGN_W/SIGN_H in
        // tools/build_arcade_art.py (CI checks). If the overlay fails, the baked sign still reads fine.
        private const int Scale = 4;
        private const int SignX = 32;
        private const int SignY = 46;
        private const int SignW = 48;
        private const int SignH = 22;
        private const int SignFrames = 5;
        internal const int DefaultSignFrameIntervalMs = 240;
        private const int MinSignFrameIntervalMs = 180;
        private const int MaxSignFrameIntervalMs = 360;
        private ModConfig Config = null!;
        private Harmony? harmony;
        internal static ModEntry Instance { get; private set; } = null!;
        private Texture2D? signFrames;
        private bool signFailed;
        private bool renderErrorLogged;

        public override void Entry(IModHelper helper)
        {
            Instance = this;
            Config = helper.ReadConfig<ModConfig>();
            Config.SignFrameIntervalMs = Math.Clamp(Config.SignFrameIntervalMs, MinSignFrameIntervalMs, MaxSignFrameIntervalMs);
            harmony = new Harmony(ModManifest.UniqueID);
            var ctor = AccessTools.Constructor(typeof(OptionsPage), new[] { typeof(int), typeof(int), typeof(int), typeof(int) });
            if (ctor != null)
                harmony.Patch(ctor, postfix: new HarmonyMethod(typeof(ModEntry), nameof(OptionsPageConstructorPostfix)));
            else
                Monitor.Log("Could not find the Stardew OptionsPage constructor; Arcade settings entry unavailable.", LogLevel.Error);
            helper.Events.Content.AssetRequested += OnAssetRequested;
            helper.Events.Display.RenderedWorld += OnRenderedWorld;
            helper.Events.GameLoop.SaveLoaded += (_, _) => SelfCheck("SaveLoaded");
            helper.Events.GameLoop.DayStarted += (_, _) => SelfCheck("DayStarted");
            Monitor.Log($"Arcade {ModManifest.Version} ready; sign frame interval is {Config.SignFrameIntervalMs} ms.", LogLevel.Info);
        }

        private static void OptionsPageConstructorPostfix(OptionsPage __instance)
        {
            foreach (OptionsElement option in __instance.options)
                if (option is OptionsButton && option.label == "BentleyPlayz Arcade")
                    return;
            __instance.options.Add(new OptionsButton("BentleyPlayz Arcade", () =>
            {
                Game1.activeClickableMenu = new ArcadeSettingsMenu(Instance.Config.SignFrameIntervalMs, Instance.SetSignFrameInterval);
            }));
        }

        private void SetSignFrameInterval(int milliseconds)
        {
            Config.SignFrameIntervalMs = Math.Clamp(milliseconds, MinSignFrameIntervalMs, MaxSignFrameIntervalMs);
        }

        internal void SaveSettings() => Helper.WriteConfig(Config);

        private void OnAssetRequested(object? sender, AssetRequestedEventArgs e)
        {
            if (e.Name.IsEquivalentTo(ExteriorAsset))
            {
                e.LoadFromModFile<Microsoft.Xna.Framework.Graphics.Texture2D>("assets/ArcadeExterior.png", AssetLoadPriority.Exclusive);
                return;
            }
            if (!e.NameWithoutLocale.IsEquivalentTo("Data/Buildings"))
                return;

            e.Edit(asset =>
            {
                try
                {
                    var data = asset.AsDictionary<string, BuildingData>().Data;
                    data[BuildingId] = new BuildingData
                    {
                        Name = "BentleyPlayz Arcade",
                        NameForGeneralType = "Arcade",
                        Description = "A lively place for games, friendly competition, and fun.",
                        Texture = ExteriorAsset,
                        SourceRect = new Rectangle(0, 0, 112, 128),
                        Size = new Point(7, 3),
                        HumanDoor = new Point(3, 2),
                        Builder = "Robin",
                        BuildCost = 0,
                        BuildDays = 1,
                        BuildMaterials = new List<BuildingMaterial>
                        {
                            new BuildingMaterial { ItemId = "(O)388", Amount = 100 },
                            new BuildingMaterial { ItemId = "(O)390", Amount = 20 }
                        },
                        IndoorMap = "Shed2",
                        IndoorMapType = "StardewValley.Shed",
                        DrawShadow = true,
                        FadeWhenBehind = true,
                        AllowsFlooringUnderneath = true
                    };
                    Monitor.Log($"Registered {BuildingId} (texture '{ExteriorAsset}', 7x3, door 3,2, Shed2 interior).", LogLevel.Info);
                }
                catch (Exception ex)
                {
                    Monitor.Log($"Could not register {BuildingId}: {ex}", LogLevel.Error);
                }
            });
        }

        private Texture2D? GetSignFrames()
        {
            if (signFrames != null || signFailed)
                return signFrames;
            try
            {
                signFrames = Helper.ModContent.Load<Texture2D>("assets/ArcadeSignFrames.png");
                if (signFrames.Width != SignW * SignFrames || signFrames.Height != SignH)
                    Monitor.Log($"Sign frames are {signFrames.Width}x{signFrames.Height}, expected {SignW * SignFrames}x{SignH}; flashing may look wrong.", LogLevel.Warn);
            }
            catch (Exception ex)
            {
                signFailed = true;
                Monitor.Log($"Could not load sign frames; the baked sign is still shown, flashing disabled: {ex.Message}", LogLevel.Error);
            }
            return signFrames;
        }

        private void OnRenderedWorld(object? sender, RenderedWorldEventArgs e)
        {
            try
            {
                if (!Context.IsWorldReady || Game1.currentLocation is not Farm farm)
                    return;
                Texture2D? frames = GetSignFrames();
                if (frames is null)
                    return;

                int interval = Math.Clamp(Config.SignFrameIntervalMs, MinSignFrameIntervalMs, MaxSignFrameIntervalMs);
                int frame = (int)(Game1.currentGameTime.TotalGameTime.TotalMilliseconds / interval) % SignFrames;
                foreach (Building building in farm.buildings)
                {
                    if (building.buildingType.Value != BuildingId || building.isUnderConstruction())
                        continue;
                    // Exterior is 8 tiles (128 px) tall, bottom-aligned to the 3-tile footprint.
                    Vector2 topLeft = new(building.tileX.Value * 64f, (building.tileY.Value + 3 - 8) * 64f);
                    Vector2 world = topLeft + new Vector2(SignX * Scale, SignY * Scale);
                    Vector2 screen = Game1.GlobalToLocal(Game1.viewport, world);
                    Rectangle source = new(frame * SignW, 0, SignW, SignH);
                    e.SpriteBatch.Draw(frames, screen, source, Color.White, 0f, Vector2.Zero, Scale, SpriteEffects.None, 0f);
                }
            }
            catch (Exception ex)
            {
                if (!renderErrorLogged)
                {
                    renderErrorLogged = true;
                    Monitor.Log($"Sign overlay render failed (logged once): {ex.Message}", LogLevel.Error);
                }
            }
        }

        private void SelfCheck(string stage)
        {
            try
            {
                var buildings = Game1.content.Load<Dictionary<string, BuildingData>>("Data/Buildings");
                if (!buildings.TryGetValue(BuildingId, out BuildingData? entry) || entry is null)
                {
                    Monitor.Log($"[{stage}] SELF-CHECK FAILED: {BuildingId} is not in Data/Buildings.", LogLevel.Error);
                    return;
                }
                if (entry.Texture != ExteriorAsset || entry.Size.X != 7 || entry.Size.Y != 3)
                    Monitor.Log($"[{stage}] SELF-CHECK FAILED: building data was altered by another mod (Texture='{entry.Texture}', Size={entry.Size}).", LogLevel.Error);
                var tex = Game1.content.Load<Microsoft.Xna.Framework.Graphics.Texture2D>(ExteriorAsset);
                if (tex.Width != 112 || tex.Height != 128)
                    Monitor.Log($"[{stage}] SELF-CHECK FAILED: exterior is {tex.Width}x{tex.Height}, expected 112x128.", LogLevel.Error);
                else
                    Monitor.Log($"[{stage}] Self-check OK: building registered, exterior {tex.Width}x{tex.Height}.", LogLevel.Info);
            }
            catch (Exception ex)
            {
                Monitor.Log($"[{stage}] SELF-CHECK FAILED while loading arcade assets: {ex.Message}", LogLevel.Error);
            }
        }
    }

    internal sealed class ModConfig
    {
        public int SignFrameIntervalMs { get; set; } = ModEntry.DefaultSignFrameIntervalMs;
    }
}
