using System.IO;
using System.Text.Json;
using System.Text.Json.Nodes;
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
        private const int Scale = 4;
        private Texture2D marquee = null!;

        public override void Entry(IModHelper helper)
        {
            marquee = helper.ModContent.Load<Texture2D>("assets/ArcadeMarquee.png");
            helper.Events.Content.AssetRequested += OnAssetRequested;
            helper.Events.Display.RenderedWorld += OnRenderedWorld;
            Monitor.Log("Custom arcade building and animated marquee loaded.", LogLevel.Info);
        }

        private void OnAssetRequested(object? sender, AssetRequestedEventArgs e)
        {
            if (!e.NameWithoutLocale.IsEquivalentTo("Data/Buildings"))
                return;
            e.Edit(asset =>
            {
                var data = asset.AsDictionary<string, BuildingData>().Data;
                if (!data.TryGetValue("Big Shed", out BuildingData? original) || original is null)
                {
                    Monitor.Log("Big Shed reference entry missing; arcade building wasn't registered.", LogLevel.Error);
                    return;
                }
                string path = Path.Combine(Helper.DirectoryPath, "assets", "ArcadeBuilding.json");
                JsonObject custom = JsonNode.Parse(File.ReadAllText(path))!.AsObject();
                JsonObject arcade = JsonSerializer.SerializeToNode(original)!.AsObject();
                foreach (var property in custom)
                    arcade[property.Key] = property.Value is null ? null : JsonNode.Parse(property.Value.ToJsonString());

                // Use SMAPI's actual key for the file in the assets subfolder.
                // A manually constructed key can omit the subfolder and leave
                // the building with an unresolved texture at runtime.
                arcade["Texture"] = Helper.ModContent.GetInternalAssetName("assets/ArcadeExterior.png").Name;

                data[BuildingId] = JsonSerializer.Deserialize<BuildingData>(arcade.ToJsonString())!;
            });
        }

        private void OnRenderedWorld(object? sender, RenderedWorldEventArgs e)
        {
            if (Game1.currentLocation is not Farm farm)
                return;
            int frame = (int)(Game1.currentGameTime.TotalGameTime.TotalMilliseconds / 140.0) % 5;
            foreach (Building building in farm.buildings)
            {
                if (building.buildingType.Value != BuildingId)
                    continue;
                Vector2 topLeft = new Vector2(building.tileX.Value * 64f, (building.tileY.Value - 5) * 64f);
                Vector2 world = topLeft + new Vector2(32 * Scale, 32 * Scale);
                Vector2 screen = Game1.GlobalToLocal(Game1.viewport, world);
                Rectangle source = new Rectangle(frame * 48, 0, 48, 16);
                e.SpriteBatch.Draw(marquee, screen, source, Color.White, 0f, Vector2.Zero, Scale, SpriteEffects.None, 0f);
            }
        }
    }
}
