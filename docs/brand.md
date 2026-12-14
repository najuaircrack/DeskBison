# DeskBison logo and name

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/deskbison-dark.svg">
  <img src="assets/deskbison.svg" alt="DeskBison" width="360">
</picture>

Write **DeskBison** as one word with a capital D and B. Use **DeskBison Studio** for the browser interface. The Python package, CLI and project files use lowercase `deskbison`.

## Choose the artwork

| Placement | SVG | Colors |
| --- | --- | --- |
| White or light background | [Full logo](assets/deskbison.svg) | Blue `#385BE9` and navy `#101932` |
| Dark background | [Full logo for dark mode](assets/deskbison-dark.svg) | Blue `#7896FF` and white `#F1F5FF` |
| Square icon or avatar | [Bison mark](assets/deskbison-mark.svg) | Blue `#385BE9` |
| Studio navigation and browser tab | [Studio icon](../web/public/favicon.svg) | Studio accent `#6D8BFF` |

The bison faces right. The horn, eye and legs use the background as negative space. Keep the artwork on a plain surface, preserve the aspect ratio and leave space around the silhouette. All lettering is drawn as paths, so the logo works offline without a font download.

Use the full logo where the name needs to be read. Use the mark alone at icon sizes. For an image that carries the name, set the accessible text to `DeskBison`. When the name is already printed beside the icon, set `alt=""` on the decorative image.

The [README](../README.md) uses a `picture` element to select the dark version. Studio takes the icon from `web/public/`. After changing it, [rebuild Studio](../web/README.md#test-and-package) and verify the served `/favicon.svg` in the packaged application.
