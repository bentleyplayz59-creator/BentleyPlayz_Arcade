using System;
using Microsoft.Xna.Framework;
using Microsoft.Xna.Framework.Graphics;
using Microsoft.Xna.Framework.Input;
using StardewValley;
using StardewValley.Menus;

namespace BentleyPlayz.Arcade
{
    internal sealed class ArcadeSettingsMenu : IClickableMenu
    {
        private const int MinIntervalMs = 180;
        private const int MaxIntervalMs = 360;
        private readonly Action<int> setInterval;
        private readonly Rectangle sliderTrack;
        private readonly Rectangle backButton;
        private int intervalMs;
        private bool dragging;

        public ArcadeSettingsMenu(int currentIntervalMs, Action<int> setInterval)
            : base((Game1.uiViewport.Width - 720) / 2, (Game1.uiViewport.Height - 420) / 2, 720, 420, true)
        {
            this.setInterval = setInterval;
            intervalMs = Math.Clamp(currentIntervalMs, MinIntervalMs, MaxIntervalMs);
            sliderTrack = new Rectangle(xPositionOnScreen + 150, yPositionOnScreen + 232, 420, 24);
            backButton = new Rectangle(xPositionOnScreen + width / 2 - 100, yPositionOnScreen + height - 92, 200, 64);
        }

        private void UpdateFromMouse(int mouseX)
        {
            float amount = MathHelper.Clamp((mouseX - sliderTrack.X) / (float)sliderTrack.Width, 0f, 1f);
            intervalMs = (int)Math.Round(MinIntervalMs + amount * (MaxIntervalMs - MinIntervalMs));
            setInterval(intervalMs);
        }

        public override void receiveLeftClick(int x, int y, bool playSound = true)
        {
            base.receiveLeftClick(x, y, playSound);
            if (sliderTrack.Contains(x, y))
            {
                dragging = true;
                UpdateFromMouse(x);
                Game1.playSound("shiny4");
                return;
            }
            if (backButton.Contains(x, y))
            {
                ModEntry.Instance.SaveSettings();
                Game1.playSound("smallSelect");
                Game1.activeClickableMenu = new GameMenu(6);
            }
        }

        public override void leftClickHeld(int x, int y)
        {
            base.leftClickHeld(x, y);
            if (dragging)
                UpdateFromMouse(x);
        }

        public override void releaseLeftClick(int x, int y)
        {
            base.releaseLeftClick(x, y);
            if (dragging)
            {
                dragging = false;
                ModEntry.Instance.SaveSettings();
            }
        }

        public override void receiveKeyPress(Keys key)
        {
            if (key == Keys.Escape)
            {
                ModEntry.Instance.SaveSettings();
                Game1.activeClickableMenu = new GameMenu(6);
                return;
            }
            if (key == Keys.Left || key == Keys.Right)
            {
                intervalMs = Math.Clamp(intervalMs + (key == Keys.Left ? -10 : 10), MinIntervalMs, MaxIntervalMs);
                setInterval(intervalMs);
                ModEntry.Instance.SaveSettings();
                Game1.playSound("shiny4");
                return;
            }
            base.receiveKeyPress(key);
        }

        public override void draw(SpriteBatch b)
        {
            IClickableMenu.drawTextureBox(b, xPositionOnScreen, yPositionOnScreen, width, height, Color.White);
            base.draw(b);
            Utility.drawTextWithShadow(b, "BentleyPlayz Arcade", Game1.dialogueFont,
                new Vector2(xPositionOnScreen + 64, yPositionOnScreen + 48), Game1.textColor);
            Utility.drawTextWithShadow(b, "Sign animation speed", Game1.dialogueFont,
                new Vector2(xPositionOnScreen + 112, yPositionOnScreen + 150), Game1.textColor);
            Utility.drawTextWithShadow(b, "Faster", Game1.smallFont,
                new Vector2(sliderTrack.X, sliderTrack.Y + 42), Game1.textColor);
            Utility.drawTextWithShadow(b, "Slower", Game1.smallFont,
                new Vector2(sliderTrack.Right - Game1.smallFont.MeasureString("Slower").X, sliderTrack.Y + 42), Game1.textColor);
            IClickableMenu.drawTextureBox(b, Game1.mouseCursors, new Rectangle(403, 383, 6, 6),
                sliderTrack.X, sliderTrack.Y + 8, sliderTrack.Width, 8, Color.White, 4f, false);
            float amount = (intervalMs - MinIntervalMs) / (float)(MaxIntervalMs - MinIntervalMs);
            int thumbX = sliderTrack.X + (int)(amount * sliderTrack.Width) - 20;
            b.Draw(Game1.mouseCursors, new Vector2(thumbX, sliderTrack.Y - 1),
                new Rectangle(420, 441, 10, 6), Color.White, 0f, Vector2.Zero, 4f,
                SpriteEffects.None, 0.9f);
            string value = $"{intervalMs} ms per frame  ({1000f / intervalMs:0.0} frames/sec)";
            Vector2 valueSize = Game1.smallFont.MeasureString(value);
            Utility.drawTextWithShadow(b, value, Game1.smallFont,
                new Vector2(xPositionOnScreen + (width - valueSize.X) / 2f, yPositionOnScreen + 292), Game1.textColor);
            IClickableMenu.drawTextureBox(b, backButton.X, backButton.Y, backButton.Width, backButton.Height, Color.White);
            Vector2 backSize = Game1.dialogueFont.MeasureString("Back to Options");
            Utility.drawTextWithShadow(b, "Back to Options", Game1.dialogueFont,
                new Vector2(backButton.Center.X - backSize.X / 2f, backButton.Center.Y - backSize.Y / 2f), Game1.textColor);
            drawMouse(b);
        }
    }
}
