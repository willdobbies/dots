import sys

# Mapping from Kitty keys to Foot keys
KEY_MAP = {
    "foreground": "foreground",
    "background": "background",
    "selection_foreground": "selection-foreground",
    "selection_background": "selection-background",
    "url_color": "urls",
    "color0": "regular0", "color1": "regular1", "color2": "regular2", "color3": "regular3",
    "color4": "regular4", "color5": "regular5", "color6": "regular6", "color7": "regular7",
    "color8": "bright0",  "color9": "bright1",  "color10": "bright2", "color11": "bright3",
    "color12": "bright4", "color13": "bright5", "color14": "bright6", "color15": "bright7",
}

def convert(kitty_file, foot_file):
    foot_lines = ["[colors]"] # Use [colors] for older Foot versions (< 1.18)
    cursor_colors = []

    with open(kitty_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue

            key, val = parts[0], parts[1].lstrip("#")
            if key in KEY_MAP:
                foot_lines.append(f"{KEY_MAP[key]}={val}")
            elif key == "cursor":
                cursor_colors.append(val)
            elif key == "cursor_text_color":
                cursor_colors.insert(0, val)

    # Foot defines cursor as: cursor=<text_color> <cursor_color>
    # if len(cursor_colors) == 2:
    #     foot_lines.append(f"cursor={cursor_colors[0]} {cursor_colors[1]}")

    with open(foot_file, "w") as out:
        out.write("\n".join(foot_lines) + "\n")

if __name__ == "__main__":
    convert(sys.argv[1], sys.argv[2])
