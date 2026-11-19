#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-19"
ACTIVE_SINCE = "2026-10-20"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft macOS"
SLUG = "Awesome-Craft-macOS"
TAGLINE = "A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools."
SVG = "craft-macos.svg"
SVG_ALT = "Pixel-art workshop with a tiled window grid, a menu-bar strip and a terminal on a workbench, labelled CRAFT MACOS"
LEAD = (
    "Open-source tools now cover a large part of a macOS workstation: tiling window managers, "
    "menu bar utilities, launchers and keyboard customisation, package managers and dotfiles, "
    "terminals, system utilities, media and screenshot tools, virtual machines and containers, "
    "Swift app development, and privacy tools. The Raycast app itself is closed-source; this list "
    "includes only the official extensions repository. Alfred and OrbStack are closed-source and "
    "are not listed. AlDente is no longer open source, so it is not listed. Agent desktop and "
    "computer-use tools such as agent-desktop are listed in Awesome Craft Agents. Screen recorders "
    "such as OBS Studio, Cap and ShareX are listed in Awesome Craft Video. Steam, Proton and Wine "
    "gaming tools are listed in Awesome Craft Steam. Copilot for Xcode is listed in Awesome Craft "
    "GitHub. Broader security scanners such as osquery are listed in Awesome Craft Cybersecurity. "
    "This list does not include piracy tools, cracks or licence-bypass utilities, and it does not "
    "use company logos. Every GitHub entry below was checked on 2026-11-19. Check each project's "
    "licence before you use it. Source-available or non-OSI licences, including Pearcleaner's "
    "Commons Clause and Tart's Functional Source License, are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it on a Mac or in a product. Pearcleaner uses "
    "Apache-2.0 with Commons Clause, which is not an OSI licence and does not allow selling the "
    "software. Tart uses the Functional Source License 1.1 (ALv2 future licence), which is not "
    "an OSI licence and restricts competing use. Some trees, including WezTerm, Sparkle and Tuist, "
    "mix a primary licence with additional font, component or server licences. Where GitHub "
    "reported no standard SPDX licence but a licence file in the tree could be read, the entry "
    "text names it."
)

C = [
    (
        "Window management and tiling",
        None,
        [
            (
                "AeroSpace",
                "nikitabobko/AeroSpace",
                "An i3-like tiling window manager for macOS, targeted at advanced users and developers.",
            ),
            (
                "Amethyst",
                "ianyh/Amethyst",
                "An automatic tiling window manager for macOS à la xmonad.",
            ),
            (
                "Rectangle",
                "rxhanson/Rectangle",
                "Moves and resizes windows on macOS with keyboard shortcuts and snap areas. GitHub reports no standard SPDX licence; the licence file is MIT.",
            ),
            (
                "skhd",
                "koekeishiya/skhd",
                "A simple hotkey daemon for macOS. This snapshot last saw a push on 2025-12-09.",
            ),
            (
                "yabai",
                "asmvik/yabai",
                "A tiling window manager for macOS based on binary space partitioning. The koekeishiya/yabai path redirects here.",
            ),
        ],
    ),
    (
        "Menu bar and system UI",
        None,
        [
            (
                "Hidden Bar",
                "dwarvesf/hidden",
                "An ultra-light macOS utility that helps hide menu bar icons.",
            ),
            (
                "Ice",
                "jordanbaird/Ice",
                "A powerful menu bar manager for macOS. This snapshot last saw a push on 2025-09-20.",
            ),
            (
                "SketchyBar",
                "FelixKratz/SketchyBar",
                "A highly flexible, customizable status bar replacement for macOS, aimed at people who like playing with shell scripts.",
            ),
            (
                "Stats",
                "exelban/stats",
                "A macOS system monitor in your menu bar.",
            ),
            (
                "SwiftBar",
                "swiftbar/SwiftBar",
                "A powerful macOS menu bar customization tool.",
            ),
        ],
    ),
    (
        "Launchers and productivity",
        None,
        [
            (
                "Espanso",
                "espanso/espanso",
                "A privacy-first, cross-platform text expander written in Rust.",
            ),
            (
                "Hammerspoon",
                "Hammerspoon/hammerspoon",
                "A tool for powerful automation of macOS. At its core, Hammerspoon is a bridge between the operating system and a Lua scripting engine. The README still refers to the system as OS X.",
            ),
            (
                "Karabiner-Elements",
                "pqrs-org/Karabiner-Elements",
                "A powerful tool for customizing keyboards on macOS.",
            ),
            (
                "Raycast Extensions",
                "raycast/extensions",
                "The official repository of everything you need to extend Raycast. The Raycast app itself is closed-source and is not listed here.",
            ),
            (
                "Ueli",
                "oliverschwendener/ueli",
                "A cross-platform keystroke launcher.",
            ),
        ],
    ),
    (
        "Package managers and dev setup",
        None,
        [
            (
                "chezmoi",
                "twpayne/chezmoi",
                "A tool to manage your dotfiles across multiple diverse machines, securely.",
            ),
            (
                "Homebrew",
                "Homebrew/brew",
                "A volunteer-run, non-profit package manager used to install and update software, including on macOS.",
            ),
            (
                "MacPorts",
                "macports/macports-base",
                "The command-line client for MacPorts, a package management system for macOS.",
            ),
            (
                "mas",
                "mas-cli/mas",
                "A Mac App Store command-line interface.",
            ),
            (
                "mise",
                "jdx/mise",
                "A tool for managing development tools, environment variables and task running.",
            ),
            (
                "nix-darwin",
                "nix-darwin/nix-darwin",
                "A tool for managing your macOS system using Nix. The LnL7/nix-darwin path redirects here.",
            ),
        ],
    ),
    (
        "Terminals and shells",
        None,
        [
            (
                "Alacritty",
                "alacritty/alacritty",
                "A modern, cross-platform, OpenGL terminal emulator that comes with sensible defaults.",
            ),
            (
                "Ghostty",
                "ghostty-org/ghostty",
                "A fast, native, feature-rich terminal emulator, also available as a C-compatible library for embedding a terminal.",
            ),
            (
                "iTerm2",
                "gnachman/iTerm2",
                "A terminal emulator for macOS.",
            ),
            (
                "kitty",
                "kovidgoyal/kitty",
                "A fast, feature-rich, GPU-based terminal emulator, described in the project's documentation as made for people who live in the terminal. This repository has no root README; the description comes from docs/index.rst.",
            ),
            (
                "WezTerm",
                "wezterm/wezterm",
                "A GPU-accelerated cross-platform terminal emulator and multiplexer written in Rust. The wez/wezterm path redirects here. GitHub reports no standard SPDX licence; LICENSE.md is MIT, with bundled fonts under the SIL Open Font License.",
            ),
        ],
    ),
    (
        "System utilities and cleanup",
        None,
        [
            (
                "AltTab",
                "lwouis/alt-tab-macos",
                "A Windows-style Alt-Tab window switcher for macOS.",
            ),
            (
                "KeepingYouAwake",
                "newmarcel/KeepingYouAwake",
                "A utility that prevents your Mac from going to sleep.",
            ),
            (
                "Latest",
                "mangerlahn/Latest",
                "A free and open-source macOS utility that checks whether the apps on your Mac are up to date.",
            ),
            (
                "Maccy",
                "p0deje/Maccy",
                "A lightweight clipboard manager for macOS.",
            ),
            (
                "MonitorControl",
                "MonitorControl/MonitorControl",
                "Controls your external display brightness and volume and shows the native on-screen display, using menu bar sliders or the keyboard.",
            ),
            (
                "Pearcleaner",
                "alienator88/Pearcleaner",
                "A Mac app cleaner inspired by AppCleaner. It is source-available under Apache-2.0 with Commons Clause, which is not an OSI licence and does not grant the right to sell the software. The README says development is on hold indefinitely. This snapshot last saw a push on 2026-06-22.",
            ),
        ],
    ),
    (
        "Media and screen tools",
        None,
        [
            (
                "Flameshot",
                "flameshot-org/flameshot",
                "Powerful yet simple-to-use screenshot software.",
            ),
            (
                "Gifski",
                "sindresorhus/Gifski",
                "A macOS app that converts videos to high-quality GIFs.",
            ),
            (
                "IINA",
                "iina/iina",
                "The modern video player for macOS.",
            ),
            (
                "Kap",
                "wulkano/Kap",
                "An open-source screen recorder built with web technology. This snapshot last saw a push on 2024-02-14.",
            ),
        ],
    ),
    (
        "Virtualization and containers",
        None,
        [
            (
                "Colima",
                "abiosoft/colima",
                "Container runtimes on macOS and Linux with minimal setup.",
            ),
            (
                "container",
                "apple/container",
                "A tool for creating and running Linux containers as lightweight virtual machines on a Mac, written in Swift and optimized for Apple silicon.",
            ),
            (
                "Lima",
                "lima-vm/lima",
                "Launches Linux virtual machines with automatic file sharing and port forwarding, with a focus on running containers.",
            ),
            (
                "Tart",
                "cirruslabs/tart",
                "A tool for running macOS and Linux virtual machines on Apple Silicon, for use in CI and other automations. GitHub reports no standard SPDX licence; the licence is Functional Source License 1.1 with a later Apache-2.0 conversion (FSL-1.1-ALv2), which is not an OSI licence and restricts competing use.",
            ),
            (
                "UTM",
                "utmapp/UTM",
                "A tool for running virtual machines on iOS and macOS.",
            ),
            (
                "VirtualBuddy",
                "insidegui/VirtualBuddy",
                "A virtual machine app for virtualizing macOS 12 and later on Apple Silicon.",
            ),
        ],
    ),
    (
        "Swift and macOS app development",
        None,
        [
            (
                "Sparkle",
                "sparkle-project/Sparkle",
                "A secure and reliable software update framework for macOS. GitHub reports no standard SPDX licence; the licence file is an MIT-style licence with additional external licences for bundled files such as bsdiff.",
            ),
            (
                "Swift Composable Architecture",
                "pointfreeco/swift-composable-architecture",
                "A library, also called TCA, for building applications in a consistent and understandable way, with composition, testing and ergonomics in mind.",
            ),
            (
                "SwiftLint",
                "realm/SwiftLint",
                "A tool to enforce Swift style and conventions.",
            ),
            (
                "Tuist",
                "tuist/tuist",
                "Infrastructure for faster, more reliable build and test workflows around Xcode projects. GitHub reports no standard SPDX licence; LICENSE.md says the default licence is MIT, while content in the server/, kura/ and atlas/ directories is MPL-2.0.",
            ),
            (
                "XcodeGen",
                "yonaskolb/XcodeGen",
                "A Swift command-line tool that generates your Xcode project from your folder structure and a YAML or JSON project spec.",
            ),
            (
                "xcodes",
                "XcodesOrg/xcodes",
                "A command-line tool to install and switch between multiple versions of Xcode.",
            ),
        ],
    ),
    (
        "Security and privacy",
        None,
        [
            (
                "BlockBlock",
                "objective-see/BlockBlock",
                "Provides continual protection by monitoring persistence locations on macOS.",
            ),
            (
                "KnockKnock",
                "objective-see/KnockKnock",
                "A macOS tool, described in the README as like AutoRuns but for macOS, for inspecting persistently installed software.",
            ),
            (
                "LuLu",
                "objective-see/LuLu",
                "A free, open-source macOS firewall.",
            ),
            (
                "macOS Security and Privacy Guide",
                "drduh/macOS-Security-and-Privacy-Guide",
                "A community guide to securing and improving privacy on macOS.",
            ),
            (
                "OverSight",
                "objective-see/OverSight",
                "Monitors a Mac's microphone and webcam, alerting the user when the internal mic or camera is activated. This snapshot last saw a push on 2024-09-24.",
            ),
            (
                "Santa",
                "northpolesec/santa",
                "A binary and file access authorization system for macOS. This is the actively maintained continuation of the project formerly maintained at google/santa; the original README says Google stopped maintaining Santa in 2025.",
            ),
        ],
    ),
]

INTRO = {
    "Window management and tiling": "Tiling window managers, snap-to-edge resizers and a hotkey daemon for arranging macOS windows.\n",
    "Menu bar and system UI": "Tools for managing menu bar icons, replacing the status bar, and watching system stats from the menu bar.\n",
    "Launchers and productivity": "Keyboard launchers, text expansion and desktop automation. The Raycast and Alfred apps themselves are closed-source; only the official Raycast extensions repository is listed.\n",
    "Package managers and dev setup": "Package managers, a Mac App Store CLI, a tool version manager, a Nix module for macOS, and a dotfiles manager.\n",
    "Terminals and shells": "Terminal emulators commonly used on macOS, including several cross-platform GPU terminals and the macOS-native iTerm2.\n",
    "System utilities and cleanup": "Clipboard, window switching, display control, update checking, sleep prevention and an app cleaner. AlDente is no longer open source, so it is not listed.\n",
    "Media and screen tools": "A macOS video player, a GIF converter, a screenshot tool and a screen recorder. OBS Studio, Cap and ShareX are listed in Awesome Craft Video.\n",
    "Virtualization and containers": "Virtual machines and Linux container runtimes for Macs, including Apple Silicon guests and lightweight VMs. OrbStack is closed-source and is not listed.\n",
    "Swift and macOS app development": "A software-update framework, the Composable Architecture, linting, Xcode project generation, build infrastructure, and an Xcode version manager. Copilot for Xcode is listed in Awesome Craft GitHub.\n",
    "Security and privacy": "macOS firewall, persistence and webcam monitors, a binary authorization system, and a community hardening guide. Broader scanners such as osquery are listed in Awesome Craft Cybersecurity.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

<!--lint disable awesome-heading-->
# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
<!--lint enable awesome-heading-->

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]

# Dashboard
o.append(
    f"""
## Dashboard

<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)

# Leaderboard
ranked = sorted(starred, key=lambda t: S[t[1]]["stars"], reverse=True)
top = ranked[:10]
max_stars = S[top[0][1]]["stars"] if top else 1

def bar(n):
    width = 20
    filled = max(1, round(n / max_stars * width)) if n else 0
    return "█" * filled

medals = {0: "🥇", 1: "🥈", 2: "🥉"}
o.append("\n### 🏆 Leaderboard\n")
o.append("Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n")
o.append("<table>")
o.append('<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>')
for i, t in enumerate(top):
    rank = medals.get(i, str(i + 1))
    stars = S[t[1]]["stars"]
    o.append(
        f'<tr><td align="center">{rank}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td>'
        f'<td align="right">{fact(k(stars))}</td><td><code>{bar(stars)}</code></td></tr>'
    )
o.append("</table>\n")

# Stars by category
o.append("\n### Stars by category\n")
o.append("These category totals are ESTIMATE sums of the per-repository FACT star counts.\n")
o.append("```mermaid")
o.append("pie showData")
o.append("    title Combined GitHub stars by category")
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    o.append(f'    "{n}" : {sub_stars}')
o.append("```\n")

# Licences
from collections import Counter

lc = Counter(LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"]) for t in tools)
badge_bits = []
for name, count in lc.most_common():
    label = name.replace("-", "--")
    badge_bits.append(f"![{name}](https://img.shields.io/badge/{U.quote(label)}-{count}-64748b?style=flat-square)")
o.append("### Licences\n")
o.append(" ".join(badge_bits) + "\n")
o.append(
    "These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
