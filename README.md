# Dotfiles

A personal macOS configuration built around a simple, clean, and cohesive desktop experience.

The setup focuses on consistency, minimalism, and practical workflows rather than unnecessary customization.

## Showcase

<p align="center">
  <img src="screenshots/01.png" width="49%" alt="Desktop setup 1">
  <img src="screenshots/02.png" width="49%" alt="Desktop setup 2">
  <img src="screenshots/03.png" width="49%" alt="Desktop setup 3">
  <img src="screenshots/04.png" width="49%" alt="Desktop setup 4">
  <img src="screenshots/05.png" width="49%" alt="Desktop setup 5">
  <img src="screenshots/06.png" width="49%" alt="Desktop setup 6">
</p>

## Components

| Component | Purpose |
|---|---|
| [Ghostty](https://ghostty.org/) | Terminal emulator, themes, and cursor shader |
| [Rift](https://github.com/PCMan1/rift) | Window management and directional swapping |
| [Yabai](https://github.com/koekeishiya/yabai) | Window management and system integration |
| [SketchyBar](https://github.com/FelixKratz/SketchyBar) | Custom menu bar |
| [Borders](https://github.com/FelixKratz/JankyBorders) | Window borders |
| [Karabiner-Elements](https://karabiner-elements.pqrs.org/) | Keyboard customization |
| [Fastfetch](https://github.com/fastfetch-cli/fastfetch) | System information |
| [Starship](https://starship.rs/) | Shell prompt |

## Structure

```text
.
├── borders/
├── fastfetch/
├── ghostty/
│   ├── shaders/
│   └── themes/
├── karabiner/
├── rift/
│   └── scripts/
├── sketchybar/
│   ├── items/
│   └── plugins/
├── yabai/
├── starship.toml
└── .gitignore
```

## Requirements

- macOS
- Homebrew
- Applications and utilities listed above

Supports Apple Silicon and Intel Macs, subject to dependency availability.

## Installation

Configurations are organized by application. Review each configuration and its dependencies before integrating them into your system.

Some components require additional system permissions or setup.

## Credits

- [Rosé Pine](https://github.com/rose-pine)
- [Tokyo Night](https://github.com/folke/tokyonight.nvim)
- [Cursor Shaders](https://github.com/sahaj-b/cursor-shaders)

Third-party themes and shaders retain their respective upstream attribution and licensing. Refer to their original projects for license terms.

---

Personal configuration maintained for macOS.
