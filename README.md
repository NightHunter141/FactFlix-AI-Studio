# FactFlix AI Studio

<p align="center">
  <strong>Turning fascinating science into cinematic short videos.</strong>
  <br />
  An AI-assisted production workflow combining research, Hindi narration, Blender animation and English captions.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-In_Development-orange?style=for-the-badge" alt="Project status: In development" />
  <img src="https://img.shields.io/badge/Format-YouTube_Shorts-red?style=for-the-badge" alt="YouTube Shorts" />
  <img src="https://img.shields.io/badge/3D-Visuals%20with%20Blender-blue?style=for-the-badge" alt="Blender" />
</p>

---

## Overview

**FactFlix AI Studio** is an experimental AI-assisted video production project focused on making science and interesting facts easier to understand through short, visually engaging stories.

The workflow brings together AI-assisted research and scripting, Hindi text-to-speech narration, animated scientific visualisations, a recurring 2D mascot, and English captions. Blender is used to build and animate scenes and assemble the final vertical video.

The goal is not simply to generate videos automatically. It is to create **engaging science stories** with strong hooks, clear explanations, cinematic visuals and efficient production.

## Production pipeline

The current workflow moves from a topic idea to a finished short:

```mermaid
flowchart TD
    A[Science topic or idea] --> B[Research and script]
    B --> C[Hindi narration]
    C --> D[Blender scene creation]
    D --> E[Animation and 2D mascot]
    E --> F[English captions and sound]
    F --> G[Final vertical video]
```

1. **Choose a topic** — Start with a surprising scientific question or fact.
2. **Research and write** — Develop an accurate, concise script with a strong opening and clear payoff.
3. **Generate narration** — Create Hindi voiceover using Google Gemini text-to-speech.
4. **Build the visuals** — Create scientific environments, objects and explanations in Blender.
5. **Animate and explain** — Use purposeful camera movement, scene transitions and the 2D channel mascot.
6. **Finish the short** — Synchronise English captions, narration and sound, then render the final video.

## Creative direction

- **Short-form storytelling:** typically around 30–35 seconds, designed for vertical viewing.
- **Cinematic science visuals:** use 3D when it helps explain the idea or makes the moment more compelling.
- **A consistent 2D mascot:** keep the mascot's original 2D artwork and use it as an animated guide within the 3D scenes.
- **Viewer retention:** lead with curiosity, keep each scene purposeful and finish with a memorable reveal.
- **Scientific clarity:** make the visuals exciting without misrepresenting the science.
- **Efficient production:** favour reusable workflows and practical scene techniques over unnecessarily heavy effects.

## Technology

| Technology | Role |
| --- | --- |
| **Claude AI** | Research assistance, scripting and production orchestration |
| **Python** | Automation and production utilities |
| **Google Gemini TTS** | Hindi narration generation |
| **Blender** | 3D environments, animation, visualisation and video production |
| **Model Context Protocol (MCP)** | Connecting the AI workflow with creative tools |
| **FFmpeg** | Audio and video processing |

## Development status

**Active development.** The workflow is being tested and improved through real science-video projects. Blender-based production, narration, captions and mascot animation are part of the ongoing workflow; individual capabilities and automation may vary by project.

This repository is currently the public project home and documentation. Production scripts, assets and other implementation files will be added when they are ready to be shared. No private credentials, API keys or personal production assets should be committed.

## Roadmap

- [x] Establish the FactFlix AI Studio project and production concept
- [x] Develop a working AI-assisted narration and Blender video workflow
- [x] Produce short-form science visualisations with synchronised captions
- [ ] Improve reusable Blender scene and animation components
- [ ] Expand technical documentation and setup instructions
- [ ] Publish shareable example scripts and project resources
- [ ] Add selected screenshots and video examples

## Repository contents

At the moment, this repository contains the project README. As shareable code and documentation are prepared, this section will be updated to describe the actual files and folders.

## Contributing

Suggestions, bug reports and ideas are welcome. If you open an issue, please include enough detail to reproduce the problem or understand the proposed improvement.

Before contributing, do not include API keys, access tokens, private media, or other sensitive files.

## Author

**[NightHunter141](https://github.com/NightHunter141)**

---

<p align="center">
  <sub>Built with curiosity, AI, Python and Blender.</sub>
</p>
