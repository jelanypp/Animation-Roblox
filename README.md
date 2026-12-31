<div align="center">

# ROBLOX-JELANSTYLE
### AI-Powered Roblox-Style 3D Animation Production Skill

**Create smooth, expressive, cinematic Roblox-inspired animation workflows.**

[![License](https://img.shields.io/badge/License-MIT-111111?style=for-the-badge)](LICENSE.txt)
[![Python](https://img.shields.io/badge/Python-3.x-202020?style=for-the-badge)](https://www.python.org/)
[![AI Models](https://img.shields.io/badge/AI-Gemini%20%7C%20GPT%20%7C%20Claude-202020?style=for-the-badge)](#-ai-platform-support)

</div>

---

## ✦ Visual References

These HD references demonstrate the intended colorful Roblox-inspired 3D look, farm environment, character staging, props, and framing. They are visual references—not a required character identity.

<p align="center">
  <a href="assets/references/peanut-farm-reference-01-hd.png">
    <img src="assets/references/peanut-farm-reference-01-hd.png" alt="HD Roblox-style peanut farm scene reference, wide composition" width="320">
  </a>
  &nbsp;
  <a href="assets/references/peanut-farm-reference-02-hd.png">
    <img src="assets/references/peanut-farm-reference-02-hd.png" alt="HD Roblox-style peanut farm scene reference, closer composition" width="320">
  </a>
</p>

**Animation / motion reference:** click the animated preview to open the bundled MP4.

<p align="center">
  <a href="assets/references/animation-video-reference.mp4">
    <img src="assets/references/animation-video-preview.gif" alt="Animated preview of the Roblox-style animation reference" width="560">
  </a>
  <br><sub>▶ Open the full MP4 reference.</sub>
</p>

## ✦ About

`Roblox-jelanstyle` is an open-source AI skill and production workflow for planning polished Roblox-inspired 3D animated videos. It turns a story idea into a structured production brief with scene direction, image prompts, video prompts, camera instructions, motion guidance, audio cues, subtitles, and quality checks.

The workflow targets **smooth, high-quality animation** with cinematic camera movement, consistent visual style, detailed 3D environments, believable character motion, and careful continuity. Actual rendering is performed by the image/video tools available in the AI platform you use; this repository does not contain its own 3D renderer.

## ✦ Features

- **Smooth animation direction** — natural walk/run cycles, anticipation, follow-through, secondary motion, and eased movement.
- **Cinematic camera planning** — tracking, dolly, crane, orbit, pan, tilt, reveal, and controlled focus changes.
- **Polished 3D visual direction** — detailed Roblox-inspired worlds, lighting, materials, shadows, depth, and composition.
- **Character consistency guidance** — use the character reference you provide for each project; no personal avatar is bundled.
- **Continuity and collision QA** — check foot contact, clipping, props, spatial logic, and shot-to-shot consistency.
- **Complete audio planning** — voice-over, original music direction, ambience, foley, and sound effects.
- **Subtitle workflow** — Bahasa Indonesia by default, with an editable SRT draft.
- **Production pack builder** — storyboard, prompt pack, audio cue sheet, subtitle draft, JSON project, and local brief editor.

## ✦ AI Platform Support

The skill instructions are designed to be used with:

| AI platform | How to use |
|---|---|
| **Google Gemini** | Add/import the skill instructions where supported, or paste `SKILL.md` as project instructions. |
| **ChatGPT (GPT)** | Add the skill files to a project or provide `SKILL.md` as instructions/context. |
| **Claude** | Add the skill to a project or provide `SKILL.md` as project knowledge/instructions. |

Platform features and custom-skill import methods can differ by plan and product version. The skill provides prompts and production direction; it does not automatically connect to, call, or grant access to Gemini, GPT, Claude, or third-party video generators.

## ✦ Quick Start

### 1. Get the repository

```bash
git clone https://github.com/jelanypp/Animation-Roblox-Style.git
cd Animation-Roblox-Style
```

Or download the repository ZIP from GitHub and extract it.

### 2. Add the skill to your AI platform

Use the platform's supported project knowledge, custom instructions, or skill-import feature. Add `SKILL.md` and, when supported, the relevant files from `assets/references/`.

Suggested activation:

```text
Gunakan skill Roblox-jelanstyle.
Buat animasi Roblox-style 3D yang smooth, cinematic, detail, dan konsisten.
Gunakan reference yang tersedia sebagai arahan visual, bukan sebagai identitas karakter wajib.
```

### 3. Build the local project pack

Requirement: **Python 3**. No third-party Python packages are required.

```bash
python build.py
```

Generated files are placed in `build/`:

```text
build/
├── index.html
├── storyboard.md
├── prompt-pack.md
├── audio-cue-sheet.md
├── subtitles.srt
├── project.json
└── assets/
    └── references/
```

Create a starter project if `project.json` is missing:

```bash
python build.py --init
```

Then open `build/index.html` in a browser to use the local brief editor.

## ✦ Repository Structure

```text
Roblox-jelanstyle/
├── assets/
│   └── references/
│       ├── peanut-farm-reference-01-hd.png
│       ├── peanut-farm-reference-02-hd.png
│       ├── animation-video-reference.mp4
│       └── animation-video-preview.gif
├── examples/
│   └── project.example.json
├── templates/
│   └── index.html
├── build.py
├── COMMAND.txt
├── LICENSE.txt
├── project.json
├── README.md
└── SKILL.md
```

## ✦ Recommended Output Targets

| Setting | Recommended target |
|---|---|
| Aspect ratio | 9:16 or 16:9 |
| Vertical resolution | 1080 × 1920 |
| Landscape resolution | 1920 × 1080 |
| Frame rate | 30/60 FPS where supported |
| Visual style | Polished Roblox-inspired 3D |
| Motion | Smooth, natural, physically grounded |
| Subtitles | Enabled by default |
| Audio | Voice, original music, ambience, foley, and SFX |

These are production targets, not guarantees. Final resolution, frame rate, and motion quality depend on the image/video generation or rendering tools used.

## ✦ License

This project is open source under the MIT License. See [`LICENSE.txt`](LICENSE.txt).

---

<div align="center">

**ROBLOX-JELANSTYLE**  
*Open-source AI animation workflow.*

</div>
