using System;
using System.Collections.Generic;
using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using StardewModdingAPI;
using StardewModdingAPI.Events;
using StardewValley;
using StardewValley.Buildings;
using StardewValley.GameData.Buildings;
using StardewValley.Locations;

namespace BentleyPlayz.Arcade
{
    internal sealed class ModEntry : Mod
    {
        private const string BuildingId = "BentleyPlayz_Arcade";
        // Plain "Mods/..." key, loaded through AssetRequested exactly like a Content Patcher Load.
        // (SMAPI-internal per-mod asset keys are NOT used: the game could not resolve them on Android.)
        private const string ExteriorAsset = "Mods/BentleyPlayz.Arcade/ArcadeExterior";
        private const int Scale = 4;

        private Texture2D? marquee;
        private bool marqueeFailed;
        private bool renderErrorLogged;

        public override void Entry(IModHelper helper)
        {
            helper.Events.Content.AssetRequested += OnAssetRequested;
            helper.Events.Display.RenderedWorld += OnRenderedWorld;
            helper.Events.GameLoop.SaveLoaded += (_, _) => SelfCheck("SaveLoaded");
            helper.Events.GameLoop.DayStarted += (_, _) => SelfCheck("DayStarted");
            Monitor.Log($"Arcade {ModManifest.Version} ready; exterior asset key is '{ExteriorAsset}'.", LogLevel.Info);
        }

        private void OnAssetRequested(object? sender, AssetRequestedEventArgs e)
        {
            if (e.Name.IsEquivalentTo(ExteriorAsset))
            {
                e.LoadFromModFile<Texture2D>("assets/ArcadeExterior.png", AssetLoadPriority.Exclusive);
                return;
            }

            if (!e.NameWithoutLocale.IsEquivalentTo("Data/Buildings"))
                return;

            e.Edit(asset =>
            {
                try
                {
                    // BentleyPlayz Arcade building, built directly from game-data fields.
                    // (Do NOT round-trip BuildingData through a JSON serializer: it ignores public fields,
                    // which silently produced an all-default building with no texture.)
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
                            new BuildingMaterial { Id = "(O)388", ItemId = "(O)388", Amount = 100 },
                            new BuildingMaterial { Id = "(O)390", ItemId = "(O)390", Amount = 20 }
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

        // Runtime verification, so a broken texture/registration shows up clearly in the SMAPI log
        // instead of silently rendering the red error sprite.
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

                Texture2D tex = Game1.content.Load<Texture2D>(ExteriorAsset);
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

        private Texture2D? GetMarquee()
        {
            if (marquee != null || marqueeFailed)
                return marquee;
            try
            {
                marquee = Helper.ModContent.Load<Texture2D>("assets/ArcadeMarquee.png");
            }
            catch (Exception ex)
            {
                marqueeFailed = true;
                Monitor.Log($"Could not load marquee art; sign animation disabled: {ex.Message}", LogLevel.Error);
            }
            return marquee;
        }

        private void OnRenderedWorld(object? sender, RenderedWorldEventArgs e)
        {
            try
            {
                if (!Context.IsWorldReady || Game1.currentLocation is not Farm farm)
                    return;
                Texture2D? sign = GetMarquee();
                if (sign is null)
                    return;

                int frame = (int)(Game1.currentGameTime.TotalGameTime.TotalMilliseconds / 140.0) % 5;
                foreach (Building building in farm.buildings)
                {
                    if (building.buildingType.Value != BuildingId || building.isUnderConstruction())
                        continue;
                    // Texture is 8 tiles tall and bottom-aligned to the 3-tile footprint.
                    Vector2 topLeft = new(building.tileX.Value * 64f, (building.tileY.Value + 3 - 8) * 64f);
                    Vector2 world = topLeft + new Vector2(32 * Scale, 32 * Scale);
                    Vector2 screen = Game1.GlobalToLocal(Game1.viewport, world);
                    Rectangle source = new(frame * 48, 0, 48, 16);
                    e.SpriteBatch.Draw(sign, screen, source, Color.White, 0f, Vector2.Zero, Scale, SpriteEffects.None, 0f);
                }
            }
            catch (Exception ex)
            {
                if (!renderErrorLogged)
                {
                    renderErrorLogged = true;
                    Monitor.Log($"Marquee render failed (logged once): {ex.Message}", LogLevel.Error);
                }
            }
        }
    }
}
