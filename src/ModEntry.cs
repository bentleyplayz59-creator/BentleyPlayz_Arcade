using System;
using System.Collections.Generic;
using Microsoft.Xna.Framework;
using StardewModdingAPI;
using StardewModdingAPI.Events;
using StardewValley;
using StardewValley.GameData.Buildings;

namespace BentleyPlayz.Arcade
{
    internal sealed class ModEntry : Mod
    {
        private const string BuildingId = "BentleyPlayz_Arcade";
        private const string ExteriorAsset = "Mods/BentleyPlayz.Arcade/ArcadeExterior";

        public override void Entry(IModHelper helper)
        {
            helper.Events.Content.AssetRequested += OnAssetRequested;
            helper.Events.GameLoop.SaveLoaded += (_, _) => SelfCheck("SaveLoaded");
            helper.Events.GameLoop.DayStarted += (_, _) => SelfCheck("DayStarted");
            Monitor.Log($"Arcade {ModManifest.Version} ready; exterior asset key is '{ExteriorAsset}'.", LogLevel.Info);
        }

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
}
