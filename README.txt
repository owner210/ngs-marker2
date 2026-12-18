# Topographic Atlas theme files for BHunt

This package contains only the separate theme assets:

- `topographic-atlas.css` — navy / coastal teal / brass theme styling and contour-map background.
- `icons/*.svg` — one custom marker icon for each BHunt marker category.

## Integration with your current BHunt project

The uploaded `BHunt-topographic-theme(1).zip` already has the Topographic Atlas theme wired into `index.html`:
- the `body.topo` CSS rules are already present;
- the `topo` theme choice and localStorage selection are already present;
- the marker SVG definitions and icon-selection function are already present.

So, if you are using that exact project ZIP, **you do not need to edit any other code** to use the theme. Select **Topographic Atlas Theme (ChatGPT)** in Settings.

If you want to use these files in a different/older BHunt copy, `index.html` will need integration edits: link the CSS, add the `topo` theme class/setting option, and route each marker category to the matching SVG. The assets alone do not activate a theme.
