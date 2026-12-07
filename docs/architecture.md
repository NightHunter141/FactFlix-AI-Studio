# FactFlix AI Studio — Workflow Architecture

FactFlix AI Studio is an AI-assisted production workflow for short science videos. It combines creative direction and scripting with Hindi narration, Blender-built scientific visualisations, a recurring 2D mascot, English captions, and audio finishing.

This document describes the workflow observed during the Jupiter production. It is a production architecture, not a claim that the entire process is currently one-click or independently reproducible from this repository.

## High-level pipeline

```mermaid
flowchart TD
    A["Topic brief + mascot artwork"] --> B["Claude: research assistance and script"]
    B --> C["factflix-audio MCP"]
    C --> D["Gemini Schedar: Hindi narration WAV"]
    A --> E["Mascot layer preparation and 2D rig"]
    D --> F["Speech/pause timing"]
    E --> G["Blender mascot performance"]
    B --> H["Blender scene design"]
    H --> G
    F --> I["English phrase-level captions"]
    G --> J["Blender scene + overlay timeline"]
    I --> J
    D --> K["Python / NumPy audio mix"]
    K --> L["Blender sequencer and H.264/AAC export"]
    J --> L
    L --> M["Vertical science Short"]
```

## Components and responsibilities

| Component | Responsibility in the observed Jupiter workflow |
| --- | --- |
| Claude | Creative direction, research assistance, script writing, scene planning, and orchestration of connected tools |
| Faceless Shorts skill | Creative guidance and checklist conventions such as a hook, escalation, reveal, vertical format, and visual QA |
| factflix-audio MCP | Exposes the Hindi voice-generation action used by the production |
| Gemini TTS | Generates Hindi narration using the Schedar voice; the exact model identifier was not confirmed in the audit |
| Mascot preparation scripts | Separate the supplied 2D artwork into layers and prepare a reusable flat character rig |
| Blender 5.3 / EEVEE | Procedural environments, animation, camera work, mascot overlays, captions, and final video encoding |
| Python / NumPy | Generates and mixes synthetic sound design and music beds |
| Blender sequencer | Combines rendered visuals and audio into the final MP4 |

## Data flow

1. A topic brief and the supplied mascot artwork define the creative direction.
2. Claude drafts the narration and uses the connected voice tool to generate a Hindi WAV.
3. The narration is analysed for speech segments and pauses. In the Jupiter example, caption timings were assigned to detected phrase segments manually.
4. The mascot artwork is separated into visual layers and rigged as a 2D character.
5. Blender scripts build the scene sets, camera animation, overlays, captions, and mascot performance.
6. Python/NumPy creates a sound-design mix, including effects and a synthesised music bed.
7. Blender renders image frames and encodes the final vertical video with audio.

## Jupiter implementation details

The Jupiter session report describes six visual sections: Jupiter from space, cloud decks, the Great Red Spot, crushing atmospheric depths, a labelled interior visualisation, and a final magnetic-field reveal. The scene-generation script currently published in this repository is `blender/scripts/03_jupiter_scenes.py`.

The report describes the mascot as a 2D paper-doll/armature rig rather than a 3D character. The original supplied artwork remains the visual basis; additional mouth and pointing overlays were drawn for performance.

## Important implementation limits

- The Jupiter production was orchestrated in a live Claude/Blender session. Not every intermediate script or inline operation was saved as a standalone file.
- The audit found no single master runner for the Jupiter project.
- The session report says the caption timing was phrase-level and hand-adjusted after silence detection; it was not Whisper word-level alignment.
- The exact Gemini model name and the source/author of the factflix-audio MCP implementation remain unconfirmed.
- The Blender MCP addon was reported as outdated during the audit. It is an integration dependency, not part of the core Blender scene file.
- Several production assets and intermediate scripts described in the session report are not currently present in this public repository.
- The workflow uses machine-specific Windows paths in parts of the production scripts. It should not be described as portable without further work.

## Reproducibility status

The repository currently publishes a Jupiter Blender project file, one scene-generation script, and selected screenshots. That is useful as a project showcase, but it is **not yet a complete reproduction package**. The full mascot rig assets, all companion scripts, narration, audio mix, and render intermediates are not all included.

See [Jupiter Production](jupiter-production.md) for the case study and [Originality and Attribution](originality-and-attribution.md) for the relationship to the upstream skill.
