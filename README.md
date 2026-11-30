<div align="center">

<!--lint disable awesome-heading-->
# Awesome Craft macOS [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
<!--lint enable awesome-heading-->

> A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.

<img src="assets/craft-macos.svg" alt="Pixel-art workshop with a tiled window grid, a menu-bar strip and a terminal on a workbench, labelled CRAFT MACOS" width="100%">

![Tools](https://img.shields.io/badge/tools-54-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-10-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-1.10M-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-macOS?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-macOS/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-macOS?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-macOS/commits/main)

</div>

Open-source tools now cover a large part of a macOS workstation: tiling window managers, menu bar utilities, launchers and keyboard customisation, package managers and dotfiles, terminals, system utilities, media and screenshot tools, virtual machines and containers, Swift app development, and privacy tools. The Raycast app itself is closed-source; this list includes only the official extensions repository. Alfred and OrbStack are closed-source and are not listed. AlDente is no longer open source, so it is not listed. Agent desktop and computer-use tools such as agent-desktop are listed in Awesome Craft Agents. Screen recorders such as OBS Studio, Cap and ShareX are listed in Awesome Craft Video. Steam, Proton and Wine gaming tools are listed in Awesome Craft Steam. Copilot for Xcode is listed in Awesome Craft GitHub. Broader security scanners such as osquery are listed in Awesome Craft Cybersecurity. This list does not include piracy tools, cracks or licence-bypass utilities, and it does not use company logos. Every GitHub entry below was checked on 2026-11-19. Check each project's licence before you use it. Source-available or non-OSI licences, including Pearcleaner's Commons Clause and Tart's Functional Source License, are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Window management and tiling](#window-management-and-tiling)
- [Menu bar and system UI](#menu-bar-and-system-ui)
- [Launchers and productivity](#launchers-and-productivity)
- [Package managers and dev setup](#package-managers-and-dev-setup)
- [Terminals and shells](#terminals-and-shells)
- [System utilities and cleanup](#system-utilities-and-cleanup)
- [Media and screen tools](#media-and-screen-tools)
- [Virtualization and containers](#virtualization-and-containers)
- [Swift and macOS app development](#swift-and-macos-app-development)
- [Security and privacy](#security-and-privacy)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">54</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">1.10M</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">70.8k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">39/54</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">15</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-19. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-19. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-19. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">1.10M</span>) and combined forks (<span class="ev-est">70.8k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (54 of 54 entries for stars, 54 of 54 for forks).
- Pushed in the last 30 days (<span class="ev-est">39/54</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-20. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.


### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Alacritty</b></td><td>Terminals and shells</td><td align="right"><span class="ev-fact">66.2k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Ghostty</b></td><td>Terminals and shells</td><td align="right"><span class="ev-fact">64.2k</span></td><td><code>███████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>container</b></td><td>Virtualization and containers</td><td align="right"><span class="ev-fact">52.0k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Homebrew</b></td><td>Package managers and dev setup</td><td align="right"><span class="ev-fact">50.4k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">5</td><td><b>IINA</b></td><td>Media and screen tools</td><td align="right"><span class="ev-fact">47.2k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">6</td><td><b>Stats</b></td><td>Menu bar and system UI</td><td align="right"><span class="ev-fact">43.5k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">7</td><td><b>UTM</b></td><td>Virtualization and containers</td><td align="right"><span class="ev-fact">37.0k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">8</td><td><b>mise</b></td><td>Package managers and dev setup</td><td align="right"><span class="ev-fact">36.3k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">9</td><td><b>kitty</b></td><td>Terminals and shells</td><td align="right"><span class="ev-fact">35.7k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">10</td><td><b>MonitorControl</b></td><td>System utilities and cleanup</td><td align="right"><span class="ev-fact">34.8k</span></td><td><code>███████████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Window management and tiling" : 108526
    "Menu bar and system UI" : 106500
    "Launchers and productivity" : 66846
    "Package managers and dev setup" : 128600
    "Terminals and shells" : 214069
    "System utilities and cleanup" : 100765
    "Media and screen tools" : 106796
    "Virtualization and containers" : 160039
    "Swift and macOS app development" : 64496
    "Security and privacy" : 39527
```

### Licences

![MIT](https://img.shields.io/badge/MIT-26-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-12-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-6-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-5-64748b?style=flat-square) ![BSD-2-Clause](https://img.shields.io/badge/BSD--2--Clause-2-64748b?style=flat-square) ![Unlicense](https://img.shields.io/badge/Unlicense-1-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-1-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it on a Mac or in a product. Pearcleaner uses Apache-2.0 with Commons Clause, which is not an OSI licence and does not allow selling the software. Tart uses the Functional Source License 1.1 (ALv2 future licence), which is not an OSI licence and restricts competing use. Some trees, including WezTerm, Sparkle and Tuist, mix a primary licence with additional font, component or server licences. Where GitHub reported no standard SPDX licence but a licence file in the tree could be read, the entry text names it.

## Window management and tiling

Tiling window managers, snap-to-edge resizers and a hotkey daemon for arranging macOS windows.

- [AeroSpace](https://github.com/nikitabobko/AeroSpace) - An i3-like tiling window manager for macOS, targeted at advanced users and developers. ![Stars](https://img.shields.io/github/stars/nikitabobko/AeroSpace?style=flat-square&label=%E2%AD%90)
- [Amethyst](https://github.com/ianyh/Amethyst) - An automatic tiling window manager for macOS à la xmonad. ![Stars](https://img.shields.io/github/stars/ianyh/Amethyst?style=flat-square&label=%E2%AD%90)
- [Rectangle](https://github.com/rxhanson/Rectangle) - Moves and resizes windows on macOS with keyboard shortcuts and snap areas. GitHub reports no standard SPDX licence; the licence file is MIT. ![Stars](https://img.shields.io/github/stars/rxhanson/Rectangle?style=flat-square&label=%E2%AD%90)
- [skhd](https://github.com/asmvik/skhd) - A simple hotkey daemon for macOS. This snapshot last saw a push on 2025-12-09. ![Stars](https://img.shields.io/github/stars/asmvik/skhd?style=flat-square&label=%E2%AD%90)
- [yabai](https://github.com/asmvik/yabai) - A tiling window manager for macOS based on binary space partitioning. The koekeishiya/yabai path redirects here. ![Stars](https://img.shields.io/github/stars/asmvik/yabai?style=flat-square&label=%E2%AD%90)

## Menu bar and system UI

Tools for managing menu bar icons, replacing the status bar, and watching system stats from the menu bar.

- [Hidden Bar](https://github.com/consolelabs/hidden) - An ultra-light macOS utility that helps hide menu bar icons. ![Stars](https://img.shields.io/github/stars/consolelabs/hidden?style=flat-square&label=%E2%AD%90)
- [Ice](https://github.com/jordanbaird/Ice) - A powerful menu bar manager for macOS. This snapshot last saw a push on 2025-09-20. ![Stars](https://img.shields.io/github/stars/jordanbaird/Ice?style=flat-square&label=%E2%AD%90)
- [SketchyBar](https://github.com/FelixKratz/SketchyBar) - A highly flexible, customizable status bar replacement for macOS, aimed at people who like playing with shell scripts. ![Stars](https://img.shields.io/github/stars/FelixKratz/SketchyBar?style=flat-square&label=%E2%AD%90)
- [Stats](https://github.com/exelban/stats) - A macOS system monitor in your menu bar. ![Stars](https://img.shields.io/github/stars/exelban/stats?style=flat-square&label=%E2%AD%90)
- [SwiftBar](https://github.com/swiftbar/SwiftBar) - A powerful macOS menu bar customization tool. ![Stars](https://img.shields.io/github/stars/swiftbar/SwiftBar?style=flat-square&label=%E2%AD%90)

## Launchers and productivity

Keyboard launchers, text expansion and desktop automation. The Raycast and Alfred apps themselves are closed-source; only the official Raycast extensions repository is listed.

- [Espanso](https://github.com/espanso/espanso) - A privacy-first, cross-platform text expander written in Rust. ![Stars](https://img.shields.io/github/stars/espanso/espanso?style=flat-square&label=%E2%AD%90)
- [Hammerspoon](https://github.com/Hammerspoon/hammerspoon) - A tool for powerful automation of macOS. At its core, Hammerspoon is a bridge between the operating system and a Lua scripting engine. The README still refers to the system as OS X. ![Stars](https://img.shields.io/github/stars/Hammerspoon/hammerspoon?style=flat-square&label=%E2%AD%90)
- [Karabiner-Elements](https://github.com/pqrs-org/Karabiner-Elements) - A powerful tool for customizing keyboards on macOS. ![Stars](https://img.shields.io/github/stars/pqrs-org/Karabiner-Elements?style=flat-square&label=%E2%AD%90)
- [Raycast Extensions](https://github.com/raycast/extensions) - The official repository of everything you need to extend Raycast. The Raycast app itself is closed-source and is not listed here. ![Stars](https://img.shields.io/github/stars/raycast/extensions?style=flat-square&label=%E2%AD%90)
- [Ueli](https://github.com/oliverschwendener/ueli) - A cross-platform keystroke launcher. ![Stars](https://img.shields.io/github/stars/oliverschwendener/ueli?style=flat-square&label=%E2%AD%90)

## Package managers and dev setup

Package managers, a Mac App Store CLI, a tool version manager, a Nix module for macOS, and a dotfiles manager.

- [chezmoi](https://github.com/twpayne/chezmoi) - A tool to manage your dotfiles across multiple diverse machines, securely. ![Stars](https://img.shields.io/github/stars/twpayne/chezmoi?style=flat-square&label=%E2%AD%90)
- [Homebrew](https://github.com/Homebrew/brew) - A volunteer-run, non-profit package manager used to install and update software, including on macOS. ![Stars](https://img.shields.io/github/stars/Homebrew/brew?style=flat-square&label=%E2%AD%90)
- [MacPorts](https://github.com/macports/macports-base) - The command-line client for MacPorts, a package management system for macOS. ![Stars](https://img.shields.io/github/stars/macports/macports-base?style=flat-square&label=%E2%AD%90)
- [mas](https://github.com/mas-cli/mas) - A Mac App Store command-line interface. ![Stars](https://img.shields.io/github/stars/mas-cli/mas?style=flat-square&label=%E2%AD%90)
- [mise](https://github.com/jdx/mise) - A tool for managing development tools, environment variables and task running. ![Stars](https://img.shields.io/github/stars/jdx/mise?style=flat-square&label=%E2%AD%90)
- [nix-darwin](https://github.com/nix-darwin/nix-darwin) - A tool for managing your macOS system using Nix. The LnL7/nix-darwin path redirects here. ![Stars](https://img.shields.io/github/stars/nix-darwin/nix-darwin?style=flat-square&label=%E2%AD%90)

## Terminals and shells

Terminal emulators commonly used on macOS, including several cross-platform GPU terminals and the macOS-native iTerm2.

- [Alacritty](https://github.com/alacritty/alacritty) - A modern, cross-platform, OpenGL terminal emulator that comes with sensible defaults. ![Stars](https://img.shields.io/github/stars/alacritty/alacritty?style=flat-square&label=%E2%AD%90)
- [Ghostty](https://github.com/ghostty-org/ghostty) - A fast, native, feature-rich terminal emulator, also available as a C-compatible library for embedding a terminal. ![Stars](https://img.shields.io/github/stars/ghostty-org/ghostty?style=flat-square&label=%E2%AD%90)
- [iTerm2](https://github.com/gnachman/iTerm2) - A terminal emulator for macOS. ![Stars](https://img.shields.io/github/stars/gnachman/iTerm2?style=flat-square&label=%E2%AD%90)
- [kitty](https://github.com/kovidgoyal/kitty) - A fast, feature-rich, GPU-based terminal emulator, described in the project's documentation as made for people who live in the terminal. This repository has no root README; the description comes from docs/index.rst. ![Stars](https://img.shields.io/github/stars/kovidgoyal/kitty?style=flat-square&label=%E2%AD%90)
- [WezTerm](https://github.com/wezterm/wezterm) - A GPU-accelerated cross-platform terminal emulator and multiplexer written in Rust. The wez/wezterm path redirects here. GitHub reports no standard SPDX licence; LICENSE.md is MIT, with bundled fonts under the SIL Open Font License. ![Stars](https://img.shields.io/github/stars/wezterm/wezterm?style=flat-square&label=%E2%AD%90)

## System utilities and cleanup

Clipboard, window switching, display control, update checking, sleep prevention and an app cleaner. AlDente is no longer open source, so it is not listed.

- [AltTab](https://github.com/lwouis/alt-tab-macos) - A Windows-style Alt-Tab window switcher for macOS. ![Stars](https://img.shields.io/github/stars/lwouis/alt-tab-macos?style=flat-square&label=%E2%AD%90)
- [KeepingYouAwake](https://github.com/newmarcel/KeepingYouAwake) - A utility that prevents your Mac from going to sleep. ![Stars](https://img.shields.io/github/stars/newmarcel/KeepingYouAwake?style=flat-square&label=%E2%AD%90)
- [Latest](https://github.com/mangerlahn/Latest) - A free and open-source macOS utility that checks whether the apps on your Mac are up to date. ![Stars](https://img.shields.io/github/stars/mangerlahn/Latest?style=flat-square&label=%E2%AD%90)
- [Maccy](https://github.com/p0deje/Maccy) - A lightweight clipboard manager for macOS. ![Stars](https://img.shields.io/github/stars/p0deje/Maccy?style=flat-square&label=%E2%AD%90)
- [MonitorControl](https://github.com/MonitorControl/MonitorControl) - Controls your external display brightness and volume and shows the native on-screen display, using menu bar sliders or the keyboard. ![Stars](https://img.shields.io/github/stars/MonitorControl/MonitorControl?style=flat-square&label=%E2%AD%90)
- [Pearcleaner](https://github.com/alienator88/Pearcleaner) - A Mac app cleaner inspired by AppCleaner. It is source-available under Apache-2.0 with Commons Clause, which is not an OSI licence and does not grant the right to sell the software. The README says development is on hold indefinitely. This snapshot last saw a push on 2026-06-22. ![Stars](https://img.shields.io/github/stars/alienator88/Pearcleaner?style=flat-square&label=%E2%AD%90)

## Media and screen tools

A macOS video player, a GIF converter, a screenshot tool and a screen recorder. OBS Studio, Cap and ShareX are listed in Awesome Craft Video.

- [Flameshot](https://github.com/flameshot-org/flameshot) - Powerful yet simple-to-use screenshot software. ![Stars](https://img.shields.io/github/stars/flameshot-org/flameshot?style=flat-square&label=%E2%AD%90)
- [Gifski](https://github.com/sindresorhus/Gifski) - A macOS app that converts videos to high-quality GIFs. ![Stars](https://img.shields.io/github/stars/sindresorhus/Gifski?style=flat-square&label=%E2%AD%90)
- [IINA](https://github.com/iina/iina) - The modern video player for macOS. ![Stars](https://img.shields.io/github/stars/iina/iina?style=flat-square&label=%E2%AD%90)
- [Kap](https://github.com/wulkano/Kap) - An open-source screen recorder built with web technology. This snapshot last saw a push on 2024-02-14. Stale: last push 2024-11-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/wulkano/Kap?style=flat-square&label=%E2%AD%90)

## Virtualization and containers

Virtual machines and Linux container runtimes for Macs, including Apple Silicon guests and lightweight VMs. OrbStack is closed-source and is not listed.

- [Colima](https://github.com/abiosoft/colima) - Container runtimes on macOS and Linux with minimal setup. ![Stars](https://img.shields.io/github/stars/abiosoft/colima?style=flat-square&label=%E2%AD%90)
- [container](https://github.com/apple/container) - A tool for creating and running Linux containers as lightweight virtual machines on a Mac, written in Swift and optimized for Apple silicon. ![Stars](https://img.shields.io/github/stars/apple/container?style=flat-square&label=%E2%AD%90)
- [Lima](https://github.com/lima-vm/lima) - Launches Linux virtual machines with automatic file sharing and port forwarding, with a focus on running containers. ![Stars](https://img.shields.io/github/stars/lima-vm/lima?style=flat-square&label=%E2%AD%90)
- [Tart](https://github.com/openai/tart) - A tool for running macOS and Linux virtual machines on Apple Silicon, for use in CI and other automations. GitHub reports no standard SPDX licence; the licence is Functional Source License 1.1 with a later Apache-2.0 conversion (FSL-1.1-ALv2), which is not an OSI licence and restricts competing use. ![Stars](https://img.shields.io/github/stars/openai/tart?style=flat-square&label=%E2%AD%90)
- [UTM](https://github.com/utmapp/UTM) - A tool for running virtual machines on iOS and macOS. ![Stars](https://img.shields.io/github/stars/utmapp/UTM?style=flat-square&label=%E2%AD%90)
- [VirtualBuddy](https://github.com/insidegui/VirtualBuddy) - A virtual machine app for virtualizing macOS 12 and later on Apple Silicon. ![Stars](https://img.shields.io/github/stars/insidegui/VirtualBuddy?style=flat-square&label=%E2%AD%90)

## Swift and macOS app development

A software-update framework, the Composable Architecture, linting, Xcode project generation, build infrastructure, and an Xcode version manager. Copilot for Xcode is listed in Awesome Craft GitHub.

- [Sparkle](https://github.com/sparkle-project/Sparkle) - A secure and reliable software update framework for macOS. GitHub reports no standard SPDX licence; the licence file is an MIT-style licence with additional external licences for bundled files such as bsdiff. ![Stars](https://img.shields.io/github/stars/sparkle-project/Sparkle?style=flat-square&label=%E2%AD%90)
- [Swift Composable Architecture](https://github.com/pointfreeco/swift-composable-architecture) - A library, also called TCA, for building applications in a consistent and understandable way, with composition, testing and ergonomics in mind. ![Stars](https://img.shields.io/github/stars/pointfreeco/swift-composable-architecture?style=flat-square&label=%E2%AD%90)
- [SwiftLint](https://github.com/realm/SwiftLint) - A tool to enforce Swift style and conventions. ![Stars](https://img.shields.io/github/stars/realm/SwiftLint?style=flat-square&label=%E2%AD%90)
- [Tuist](https://github.com/tuist/tuist) - Infrastructure for faster, more reliable build and test workflows around Xcode projects. GitHub reports no standard SPDX licence; LICENSE.md says the default licence is MIT, while content in the server/, kura/ and atlas/ directories is MPL-2.0. ![Stars](https://img.shields.io/github/stars/tuist/tuist?style=flat-square&label=%E2%AD%90)
- [XcodeGen](https://github.com/yonaskolb/XcodeGen) - A Swift command-line tool that generates your Xcode project from your folder structure and a YAML or JSON project spec. ![Stars](https://img.shields.io/github/stars/yonaskolb/XcodeGen?style=flat-square&label=%E2%AD%90)
- [xcodes](https://github.com/XcodesOrg/xcodes) - A command-line tool to install and switch between multiple versions of Xcode. ![Stars](https://img.shields.io/github/stars/XcodesOrg/xcodes?style=flat-square&label=%E2%AD%90)

## Security and privacy

macOS firewall, persistence and webcam monitors, a binary authorization system, and a community hardening guide. Broader scanners such as osquery are listed in Awesome Craft Cybersecurity.

- [BlockBlock](https://github.com/objective-see/BlockBlock) - Provides continual protection by monitoring persistence locations on macOS. ![Stars](https://img.shields.io/github/stars/objective-see/BlockBlock?style=flat-square&label=%E2%AD%90)
- [KnockKnock](https://github.com/objective-see/KnockKnock) - A macOS tool, described in the README as like AutoRuns but for macOS, for inspecting persistently installed software. ![Stars](https://img.shields.io/github/stars/objective-see/KnockKnock?style=flat-square&label=%E2%AD%90)
- [LuLu](https://github.com/objective-see/LuLu) - A free, open-source macOS firewall. ![Stars](https://img.shields.io/github/stars/objective-see/LuLu?style=flat-square&label=%E2%AD%90)
- [macOS Security and Privacy Guide](https://github.com/drduh/macOS-Security-and-Privacy-Guide) - A community guide to securing and improving privacy on macOS. ![Stars](https://img.shields.io/github/stars/drduh/macOS-Security-and-Privacy-Guide?style=flat-square&label=%E2%AD%90)
- [OverSight](https://github.com/objective-see/OverSight) - Monitors a Mac's microphone and webcam, alerting the user when the internal mic or camera is activated. This snapshot last saw a push on 2024-09-24. Stale: last push 2024-09-24, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/objective-see/OverSight?style=flat-square&label=%E2%AD%90)
- [Santa](https://github.com/northpolesec/santa) - A binary and file access authorization system for macOS. This is the actively maintained continuation of the project formerly maintained at google/santa; the original README says Google stopped maintaining Santa in 2025. ![Stars](https://img.shields.io/github/stars/northpolesec/santa?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-macOS&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-macOS&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
