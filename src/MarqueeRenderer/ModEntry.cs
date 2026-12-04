using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using StardewModdingAPI;
using StardewModdingAPI.Events;
using StardewValley;
using StardewValley.Buildings;
using StardewValley.Locations;

namespace BentleyPlayz.Arcade.Marquee
{
    internal sealed class ModEntry : Mod
    {
        private const string ArcadeBuildingId = "BentleyPlayz_Arcade";
        private const int SpriteScale = 4;
        private const int MarqueeWidth = 48;
        private const int MarqueeHeight = 16;
        private const int MarqueeOffsetX = 32;
        private const int MarqueeOffsetY = 32;
        private Texture2D marqueeTexture = null!;

        public override void Entry(IModHelper helper)
        {
            marqueeTexture = helper.ModContent.Load<Texture2D>("assets/ArcadeMarquee.png");
            helper.Events.Display.RenderedWorld += OnRenderedWorld;
            Monitor.Log("Five-frame arcade marquee renderer loaded.", LogLevel.Info);
        }

        private void OnRenderedWorld(object? sender, RenderedWorldEventArgs e)
        {
            if (Game1.currentLocation is not Farm farm)
                return;

            int frame = (int)(Game1.currentGameTime.TotalGameTime.TotalMilliseconds / 140.0) % 5;
            foreach (Building building in farm.buildings)
            {
                if (building.buildingType.Value != ArcadeBuildingId)
                    continue;

                // The 7x8 source sprite extends five tiles above its 7x3 footprint.
                Vector2 spriteTopLeft = new Vector2(
                    building.tileX.Value * 64f,
                    (building.tileY.Value - 5) * 64f
                );
                Vector2 marqueeWorld = spriteTopLeft + new Vector2(
                    MarqueeOffsetX * SpriteScale,
                    MarqueeOffsetY * SpriteScale
                );
                Vector2 marqueeScreen = Game1.GlobalToLocal(Game1.viewport, marqueeWorld);
                Rectangle source = new Rectangle(frame * MarqueeWidth, 0, MarqueeWidth, MarqueeHeight);
                e.SpriteBatch.Draw(
                    marqueeTexture, marqueeScreen, source, Color.White, 0f,
                    Vector2.Zero, SpriteScale, SpriteEffects.None, 0f
                );
            }
        }
    }
}
