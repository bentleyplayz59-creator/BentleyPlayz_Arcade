#!/usr/bin/env python3
"""Build and validate the custom arcade interior using the More Drinks cafe-map pipeline."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image
import arcade_interior_art

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reference" / "BentleyPlayz_MoreDrinks" / "reference-assets" / "Maps_Shed2.tmx"
MAP_NAME = "BentleyPlayz_ArcadeInterior"
SHEET = "ArcadeInteriorTiles.png"
FIRST_GID = 4865
MAP_WIDTH = 19
ART_WIDTH = 272
ART_HEIGHT = 256
SHEET_COLUMNS = 17
SHEET_TILE_COUNT = 17 * 16


def art_gid(x, y):
    return FIRST_GID + (y - 1) * SHEET_COLUMNS + (x - 1)


def build(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    map_path = output_dir / "ArcadeInterior.tmx"
    sheet_path = output_dir / SHEET
    tree = ET.parse(SOURCE)
    root = tree.getroot()

    layers = {layer.get("name"): list(layer.find("data")) for layer in root.findall("layer")}
    assert set(("Back", "Buildings")).issubset(layers)
    back, buildings = layers["Back"], layers["Buildings"]
    for x in range(1, 18):
        # Original arcade wall art replaces only the two upper wall rows.
        for y in (1, 2):
            back[y * MAP_WIDTH + x].set("gid", str(art_gid(x, y)))
        # Original arcade floor tiles replace the walkable floor. The last
        # map row reuses the final art row because the map is one row taller.
        for y in range(3, 17):
            tile_row = min(y + 1, 16)
            back[y * MAP_WIDTH + x].set("gid", str(art_gid(x, tile_row)))
        # Keep the custom lower wall/baseboard trim above the floor.
        buildings[3 * MAP_WIDTH + x].set("gid", str(art_gid(x, 3)))

    # Stardew's floor-update pipeline requires this exact vanilla tilesheet name.
    vanilla_sheet = next(t for t in root.findall("tileset") if t.get("name") == "walls_and_floors")
    assert vanilla_sheet.get("firstgid") == "4353"
    assert vanilla_sheet.find("image").get("source").endswith("Maps_walls_and_floors")
    arcade_sheet = ET.Element("tileset", {
        "firstgid": str(FIRST_GID), "name": "z_bentley_arcade",
        "tilewidth": "16", "tileheight": "16",
        "tilecount": str(SHEET_TILE_COUNT), "columns": str(SHEET_COLUMNS)
    })
    ET.SubElement(arcade_sheet, "image", {
        "source": SHEET, "width": str(ART_WIDTH), "height": str(ART_HEIGHT)
    })
    root.append(arcade_sheet)

    # Keep vanilla floor repaint metadata intact. Only remove wallpaper metadata,
    # since the upper wall artwork is custom and should not be repainted over.
    props = root.find("properties")
    for prop in list(props):
        if prop.get("name") == "WallIDs":
            props.remove(prop)
    for group in root.findall("objectgroup"):
        for obj in list(group):
            if any(p.get("name") == "WallID" for p in obj.iter("property")):
                group.remove(obj)

    # Point the two vanilla structural tilesheets at the game's Content/Maps textures.
    for image in root.iter("image"):
        if image.get("source") != SHEET:
            image.set("source", image.get("source").split("Maps_")[-1] + ".png")

    arcade_interior_art.build().save(sheet_path, optimize=True)
    tree.write(map_path, encoding="utf-8", xml_declaration=True)
    validate(map_path, sheet_path)
    return map_path, sheet_path


def validate(map_path, sheet_path):
    root = ET.parse(map_path).getroot()
    source = ET.parse(SOURCE).getroot()
    assert root.get("width") == "19" and root.get("height") == "17"
    images = [i.get("source") for i in root.iter("image")]
    assert images == ["townInterior.png", "townInterior.png", "walls_and_floors.png", SHEET], images
    vanilla = next(t for t in root.findall("tileset") if t.get("name") == "walls_and_floors")
    assert vanilla.get("firstgid") == "4353" and vanilla.find("image").get("source") == "walls_and_floors.png"
    custom = next(t for t in root.findall("tileset") if t.get("name") == "z_bentley_arcade")
    assert custom.get("firstgid") == str(FIRST_GID) and custom.find("image").get("source") == SHEET
    with Image.open(sheet_path) as art:
        assert art.size == (ART_WIDTH, ART_HEIGHT), art.size
        assert art.getchannel("A").getextrema() == (255, 255)
        assert art.crop((0, 0, ART_WIDTH, 48)).getbbox() is not None
        assert art.crop((0, 48, ART_WIDTH, ART_HEIGHT)).getchannel("A").getextrema() == (255, 255)

    old_layers = {l.get("name"): [int(t.get("gid", 0)) for t in l.find("data")] for l in source.findall("layer")}
    new_layers = {l.get("name"): [int(t.get("gid", 0)) for t in l.find("data")] for l in root.findall("layer")}
    for name, before in old_layers.items():
        after = new_layers[name]
        assert len(before) == len(after) == MAP_WIDTH * 17
        for index, (old_gid, new_gid) in enumerate(zip(before, after)):
            x, y = index % MAP_WIDTH, index // MAP_WIDTH
            allowed = 1 <= x <= 17 and (
                (name == "Back" and 1 <= y <= 16) or (name == "Buildings" and y == 3)
            )
            if old_gid != new_gid:
                assert allowed and FIRST_GID <= new_gid < FIRST_GID + SHEET_TILE_COUNT, (
                    f"Unexpected map edit at {name} ({x},{y}): {old_gid} -> {new_gid}"
                )
    for y in range(3, 17):
        tile_row = min(y + 1, 16)
        for x in range(1, 18):
            expected = art_gid(x, tile_row)
            actual = new_layers["Back"][y * MAP_WIDTH + x]
            assert actual == expected, f"Arcade floor tile missing at ({x},{y})"
    names = {p.get("name") for p in root.iter("property")}
    assert not names.intersection({"WallIDs", "WallID"})
    assert {"FloorIDs", "FloorID"}.issubset(names), "Vanilla floor repaint metadata was not preserved"
    assert len(root.findall("objectgroup")) == len(source.findall("objectgroup"))
    print("PASS: custom upper wall art, vanilla Shed2 floor and repaint metadata, no furniture placements.")


def apply(content_dir):
    content_dir = Path(content_dir)
    build(content_dir / "assets")
    content = {
        "Format": "2.0.0",
        "Changes": [{
            "LogName": "Load the custom BentleyPlayz Arcade interior (original wallpaper, wall displays, and flooring)",
            "Action": "Load",
            "Target": "Maps/" + MAP_NAME,
            "FromFile": "assets/ArcadeInterior.tmx"
        }]
    }
    (content_dir / "content.json").write_text(
        json.dumps(content, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    import sys
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "BentleyPlayz_Arcade" / "Content"
    apply(destination)
    print("Built and wired", MAP_NAME, "in", destination)
