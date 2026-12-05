#!/usr/bin/env python3
"""Build a polished arcade exterior by retexturing the vanilla Big Shed sprite.

The source alpha silhouette and all 112x128 pixel geometry are preserved. Only
opaque pixels are recolored; the arcade logo is rendered into the original gable
sign area and the animated marquee is a separate 5-frame overlay at that same spot.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reference" / "BentleyPlayz_MoreDrinks" / "reference-assets" / "Buildings_Big Shed.png"
W, H = 112, 128
SIGN_BOX = (40, 28, 72, 44)  # original shed's small gable plaque

def rgb(hex_value):
    return tuple(int(hex_value[i:i+2], 16) for i in (1, 3, 5))

def mix(a, b, t):
    t=max(0.0,min(1.0,t))
    return tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))+(255,)

def luminance(c):
    return (0.299*c[0]+0.587*c[1]+0.114*c[2])/255

def recolor(source):
    """Retone the vanilla sprite by architectural material, preserving pixel shading."""
    img=source.copy().convert("RGBA")
    src=source.convert("RGBA")
    px=img.load()
    original=src.load()

    def tone(color, lum):
        shadow, mid, light = [rgb(c) for c in color]
        t=max(0.0,min(1.0,(lum-0.12)/0.76))
        if t < 0.52:
            return mix(shadow,mid,t/0.52)
        return mix(mid,light,(t-0.52)/0.48)

    # Restrained jewel-box arcade palette: slate teal roof, warm brick fascia,
    # and warm limestone walls. Original pixel luminance preserves highlights,
    # mortar, stone blocks, roof scallops, window frames, and wood grain.
    for y in range(H):
        for x in range(W):
            r,g,b,a=original[x,y]
            if a == 0:
                continue
            lum=luminance((r,g,b))
            if y < 55:
                palette=("#172b35","#294653","#607b7d")
            elif y < 83:
                palette=("#56323a","#80505a","#b17a70")
            elif 44 <= x <= 68 and y >= 82:
                palette=("#382b29","#65483a","#9a7654")
            else:
                palette=("#74604b","#b49a73","#e0cda5")
            px[x,y]=tone(palette,lum)+(255,)

    # No added neon stripes or hand-painted blocks: keep the vanilla facade's
    # original detail and silhouette intact.
    img.putalpha(src.getchannel("A"))
    assert ImageChops.difference(src.getchannel("A"),img.getchannel("A")).getbbox() is None
    return img

GLYPHS={
"A":["010","101","111","101","101"],"R":["110","101","110","101","101"],
"C":["011","100","100","100","011"],"D":["110","101","101","101","110"],
"E":["111","100","110","100","111"]}
def marquee():
    sheet=Image.new("RGBA",(32*5,16),(0,0,0,0))
    palettes=[("#55deb8","#fff0a0"),("#ff8b77","#fff0bd"),("#ffd34f","#fff5c6"),("#b98bff","#f5dcff"),("#5bd7ef","#e5ffff")]
    for i,(accent,glow) in enumerate(palettes):
        panel=Image.new("RGBA",(32,16),(0,0,0,0)); d=ImageDraw.Draw(panel)
        d.rectangle((0,0,31,15),fill=rgb("#211b45")+(255,),outline=rgb("#f5ca62")+(255,))
        d.rectangle((2,2,29,13),fill=rgb("#3d2b70")+(255,),outline=rgb(accent)+(255,))
        # Small four-point logo above the lettering.
        for q in [(16,3),(15,4),(16,5),(17,4)]: d.point(q,fill=rgb(glow)+(255,))
        word="ARCADE"
        for j,ch in enumerate(word):
            glyph=GLYPHS.get(ch)
            if glyph is None:
                glyph=["111","101","111","101","101"]
            for yy,row in enumerate(glyph):
                for xx,v in enumerate(row):
                    if v=="1":
                        d.point((2+j*4+xx,7+yy),fill=rgb(glow if (j+i)%2==0 else accent)+(255,))
        for x in range(3,29,5):
            d.point((x,1),fill=rgb(glow if (x+i)%2 else accent)+(255,))
            d.point((x,14),fill=rgb(accent if (x+i)%2 else glow)+(255,))
        sheet.alpha_composite(panel,(i*32,0))
    return sheet

def build(output_dir):
    output_dir.mkdir(parents=True,exist_ok=True)
    source=Image.open(SOURCE).convert("RGBA")
    assert source.size==(W,H),source.size
    exterior=recolor(source)
    exterior.save(output_dir/"ArcadeExterior.png",optimize=True)
    marquee().save(output_dir/"ArcadeMarquee.png",optimize=True)
    changed=sum(1 for a,b in zip(source.getdata(),exterior.getdata()) if a[3] and a[:3]!=b[:3])
    mask=ImageChops.difference(source.getchannel("A"),exterior.getchannel("A")).getbbox()
    assert mask is None,"Vanilla Big Shed silhouette changed"
    print(f"Vanilla Big Shed silhouette: 100% identical; retextured opaque pixels: {changed}")
    print("Generated 5 animated logo frames (32x16 each) for the original gable plaque.")

if __name__=="__main__":
    import sys
    build(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"dist"/"BentleyPlayz_Arcade"/"assets")
