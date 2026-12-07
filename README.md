# FactFlix AI Studio

<p align="center">
  <img src="assets/factflix-animated-banner.gif" alt="FactFlix — animated AI-powered science shorts banner" width="100%" />
</p>

<p align="center">
  <strong>Turning fascinating science into cinematic stories.</strong><br />
  An AI-assisted workflow for producing short, engaging science videos.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Active%20Development-16a34a?style=for-the-badge" alt="Project status: active development" />
  <img src="https://img.shields.io/badge/Content-YouTube%20Shorts-ff0033?style=for-the-badge&logo=youtube&logoColor=white" alt="Content format: YouTube Shorts" />
  <img src="https://img.shields.io/badge/Focus-AI%20Science%20Videos-6d5dfc?style=for-the-badge" alt="Project focus: AI-assisted science videos" />
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/NightHunter141/FactFlix-AI-Studio?style=flat-square&label=GitHub%20stars" alt="GitHub stars" />
  <img src="https://img.shields.io/github/forks/NightHunter141/FactFlix-AI-Studio?style=flat-square&label=Forks" alt="GitHub forks" />
  <img src="https://img.shields.io/github/last-commit/NightHunter141/FactFlix-AI-Studio/main?style=flat-square&label=Last%20updated" alt="Last updated" />
</p>

<p align="center">
  <a href="#the-idea">The idea</a> •
  <a href="#featured-production">Featured production</a> •
  <a href="#how-the-workflow-works">Workflow</a> •
  <a href="#creative-direction">Creative direction</a> •
  <a href="#repository-map">Repository map</a> •
  <a href="#documentation">Documentation</a> •
  <a href="#project-direction">Project direction</a>
</p>

---

## The idea

**FactFlix AI Studio** is an experimental AI-assisted production project focused on turning surprising science questions and fascinating facts into short, visually engaging videos.

The workflow combines AI-assisted research and scripting, Hindi narration, Blender-built scientific visualisations, an original recurring 2D mascot, and English captions. The aim is to make complex or surprising ideas feel clear, cinematic, and entertaining in a short viewing session.

> Curiosity is the hook. Science is the story. Visuals make it memorable.


## Featured production

### What Would Happen If You Fell Into Jupiter?

<p align="center">
  <a href="https://youtube.com/shorts/4AmP5vV2qSw">
    <img src="https://img.youtube.com/vi/4AmP5vV2qSw/maxresdefault.jpg" alt="What Would Happen If You Fell Into Jupiter? — FactFlix Blender Short" width="80%" />
  </a>
</p>

A cinematic science Short exploring the extreme conditions inside Jupiter. Created as part of the FactFlix production workflow, combining Blender visuals, Hindi narration, English captions, and the recurring 2D mascot.

<p align="center">
  <a href="https://youtube.com/shorts/4AmP5vV2qSw"><strong>▶ Watch the Jupiter Short on YouTube</strong></a>
  <br />
  <sub>Published on YouTube · 7 December 2026</sub>
</p>

This project is an example of the visual direction FactFlix aims for: engaging scientific storytelling, purposeful animation, and cinematic 3D environments.


## How the workflow works

```mermaid
flowchart TD
    A[Topic and supplied mascot artwork] --> B[Research and script]
    B --> C[Hindi narration with Gemini TTS]
    C --> D[Speech and pause timing]
    B --> E[Blender scene design]
    A --> F[Prepare the 2D mascot]
    D --> G[English caption timing]
    E --> H[Animation and scene assembly]
    F --> H
    G --> I[Audio and caption finishing]
    H --> I
    C --> I
    I --> J[Final vertical science Short]
```

| Stage | What happens |
| --- | --- |
| **01 · Discover** | Choose a surprising science topic with a strong curiosity hook. |
| **02 · Explain** | Research the idea and shape it into a concise, accurate script. |
| **03 · Narrate** | Generate Hindi voiceover using Google Gemini text-to-speech. |
| **04 · Visualise** | Build environments, objects, and scientific explanations in Blender. |
| **05 · Animate** | Add purposeful camera movement, scene changes, and the original 2D mascot. |
| **06 · Finish** | Synchronise English captions, narration, and sound; render the vertical video. |

If GitHub cannot display the Mermaid diagram, the six-stage table above provides the same workflow in a readable format. The diagram is intentionally kept to basic Mermaid flowchart syntax for compatibility.

## Creative direction

- **Short and focused:** usually around 30–35 seconds, in a vertical Shorts format.
- **Cinematic, not cluttered:** use 3D when it makes the science easier to understand or the moment more exciting.
- **Keep the mascot 2D:** preserve the original mascot artwork while integrating it into the 3D world.
- **Designed for retention:** open with a strong question, keep scenes moving with purpose, and deliver a satisfying reveal.
- **Science first:** exciting visuals should support the facts, not distort them.
- **Efficient production:** favour practical, reusable techniques over unnecessarily heavy scenes and effects.

## Technology

<p>
  <img src="https://img.shields.io/badge/Claude_AI-6B5B95?style=flat-square" alt="Claude AI" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Google_Gemini_TTS-4285F4?style=flat-square&logo=google&logoColor=white" alt="Google Gemini text-to-speech" />
  <img src="https://img.shields.io/badge/Blender_5.3-E87D0D?style=flat-square&logo=blender&logoColor=white" alt="Blender 5.3" />
  <img src="https://img.shields.io/badge/Model_Context_Protocol-MCP-444444?style=flat-square" alt="Model Context Protocol" />
</p>

| Tool | Role in the project |
| --- | --- |
| **Claude AI** | Research assistance, scripting, and production orchestration |
| **Python** | Automation and production utilities |
| **Google Gemini TTS** | Hindi narration generation |
| **Blender** | 3D environments, animation, and video production |
| **Model Context Protocol (MCP)** | Connecting AI workflows with creative tools |
| **FFmpeg** | Audio and video processing |

## Repository map

The repository is organised around the main parts of the production workflow:

```text
FactFlix-AI-Studio/
├── assets/
│   ├── factflix-animated-banner.gif
│   └── factflix-banner.svg
├── blender/
│   ├── scenes/
│   │   └── Jupiter_Fall_FactFlix.blend
│   └── scripts/
│       └── 03_jupiter_scenes.py
├── docs/
│   ├── architecture.md
│   ├── jupiter-production.md
│   └── originality-and-attribution.md
├── screenshots/
│   ├── jupiter-final-visuals.jpg
│   └── jupiter-scene-breakdown.jpg
├── .gitignore
└── README.md
```

The repository currently includes the Jupiter scene-generation script, its Blender project file, and selected visual breakdown images. Private credentials, temporary renders, caches, and unedited production media should stay out of the public repository.

## Documentation

- [Workflow architecture](docs/architecture.md) — how Claude, Gemini narration, the 2D mascot, Blender, captions, and audio finishing fit together.
- [Jupiter production case study](docs/jupiter-production.md) — the reported scene breakdown, mascot rig, narration, audio, and render settings.
- [Originality and attribution](docs/originality-and-attribution.md) — what was adapted from the upstream Faceless Shorts skill and what was developed for FactFlix.

The documentation distinguishes session-reported details from independently verified facts and records known reproducibility gaps.

## Development status

**Active development.** The workflow is being tested and improved through real science-video productions. AI-assisted scripting, Gemini narration, Blender-based visuals, mascot animation, and captioned Shorts are part of the current production approach. Exact automation and available resources can vary between projects.

This repository is the public home for the project and its shareable documentation. It does not claim that every part of the production process is a one-click or fully automated system.

## Project direction

FactFlix is an evolving creative-production project rather than a fixed software release. Future work is guided by three priorities:

- **Stronger visual storytelling:** refine Blender scenes, lighting, camera work, animation, and performance while keeping the workflow practical.
- **Clearer production documentation:** explain the tools, project files, and important production steps accurately, including limitations and setup requirements.
- **A richer public showcase:** add selected finished Shorts, scene breakdowns, and reusable examples when they are ready to share.

These are broad project priorities, not a release schedule or a checklist of personal tasks. The focus may change as new videos are produced.

## Contributing

Ideas, suggestions, and bug reports are welcome. When opening an issue, include enough context to explain the suggestion or reproduce the problem.

Please do not commit API keys, access tokens, private media, or other sensitive files.

## Project

**Maintainer:** [NightHunter141](https://github.com/NightHunter141)  
**Repository:** [FactFlix-AI-Studio](https://github.com/NightHunter141/FactFlix-AI-Studio)

<p align="center">
  <sub>Built with curiosity, AI, Python, and Blender. 🚀</sub>
</p>
