![Nightglass — Neon after dark](media/00-Nightglass.png)

# Nightglass Themes

Nightglass brings the colors of neon signs, winter forests and city lights to your editor. Seven near-black themes let vivid syntax stand out against deep, quiet backgrounds. Three light themes carry the same bold accents into daylight. Italic keywords and comments help you scan the code.

[Dark themes](#dark-themes) · [Light themes](#light-themes) · [Installation](#installation)

## Dark themes

### ☾ Nightglass - Blacklight

Hot pink, acid green and cyan glow against black like fluorescent ink under a UV lamp.

![Blacklight in CLion with Odin code](media/01-Blacklight.png)

### ☾ Nightglass - Garnet

A deep wine background sets off orchid pink and icy blue like light passing through red glass.

![Garnet in CLion with Odin code](media/02-Garnet.png)

### ☾ Nightglass - Rowan

Coral berries and soft green leaves bring a rowan tree’s autumn colors to a slate background.

![Rowan in CLion with Odin code](media/03-Rowan.png)

### ☾ Nightglass - Salvia

Violet blooms and lime shoots stand out against the deep green of sage leaves.

![Salvia in CLion with Odin code](media/04-Salvia.png)

### ☾ Nightglass - Solstice

Holly red, fir green and candlelight gold recall a winter forest at dusk.

![Solstice in CLion with Odin code](media/05-Solstice.png)

### ☾ Nightglass - Vesper

The first stars of evening inspired this mix of near-black violet, mint and vivid pink.

![Vesper in CLion with Odin code](media/06-Vesper.png)

### ☾ Nightglass - Voltage

Electric pink and cyan cut through deep cobalt like neon reflected in a rain-soaked street.

![Voltage in CLion with Odin code](media/07-Voltage.png)

## Light themes

### ✦ Nightglass - Daybreak

Bright berry, blue and tangerine capture the first streaks of color in a clear morning sky.

![Daybreak in CLion with Odin code](media/08-Daybreak.png)

### ✦ Nightglass - Riptide

Cobalt and hibiscus pink meet on a cool white background inspired by breaking waves.

![Riptide in CLion with Odin code](media/09-Riptide.png)

### ✦ Nightglass - Sundial

Vermilion and indigo fall across warm ivory like sharp shadows on sunlit sandstone.

![Sundial in CLion with Odin code](media/10-Sundial.png)

## Installation

1. Open Settings → Plugins and choose **Install Plugin from Disk** from the gear menu.
2. Select `Nightglass.jar` and restart the IDE if prompted.
3. Under Appearance & Behavior → Appearance, choose a Nightglass theme. The moon marks dark themes and the star marks light themes.

The screenshots show CLion with an Odin project. Syntax highlighting can vary with language plugins and editor settings.

## Build

Run `python build.py` from the repository root with Python 3.10 or later. No additional libraries are required. The installable file is `dist/Nightglass.jar`.

## Publishing

The `media/` folder holds the banner and ten CLion screenshots displayed above. Upload those files separately in the [Marketplace Media section](https://plugins.jetbrains.com/docs/marketplace/best-practices-for-listing.html). The JAR contains the themes, editor schemes, plugin icons and text descriptions.

For updates, increment the version in `src/META-INF/plugin.xml`, rebuild, and upload the new JAR to the existing listing. Keep the plugin and theme IDs unchanged.
