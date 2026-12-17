# Inkpop

Comic-book themes for [Orca](https://orca.dev): thick ink outlines, halftone dots and pop-art colors. Content only: no code runs, and installing needs no approval.

## What's included

- **App themes:** Inkpop Night (dark, night-city navy) and Inkpop Day (light, newsprint cream).
- **Terminal palettes:** Inkpop Night and Inkpop Day, matching the app themes.
- **File icons:** Inkpop Icons. Folders are halftone comic panels, code files are speech bubbles colored by language, tests are an impact burst, docs are a thought cloud, images are a framed panel and lockfiles or dotfiles are a small badge.

## Install

From a local checkout:

```sh
orca plugin install /path/to/orca-plugins/inkpop-theme
```

Then pick the themes in Orca under **Settings → Appearance**: the app theme, the terminal theme and the file icon theme are three separate choices.

## Notes

- Orca themes accept plain colors only, so the halftone dots appear on the folder icons, not behind the editor.
- Code colors are checked for at least 4.5:1 contrast against the editor background (comments at least 3:1). Run `python3 tools/contrast.py inkpop-theme/themes/*.json` from the repository root.
- Test files ending in `.test.ts`, `.test.tsx`, `.test.js`, `.test.jsx`, `.spec.ts` or `.spec.js` are mapped to the impact burst icon. Whether Orca matches these two-part endings is not yet confirmed; if it does not, those files show the speech bubble for their language.
- Orca refuses `--destructive` theme keys, so destructive buttons keep Orca's default red.
