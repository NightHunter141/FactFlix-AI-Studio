# Jupiter Production — Case Study

**Video:** [What Would Happen If You Fell Into Jupiter?](https://youtube.com/shorts/4AmP5vV2qSw)  
**Channel:** Fact Flix  
**Published:** 7 December 2026  
**Format reported by the production session:** 1080 × 1920, 30 FPS, approximately 35 seconds

This case study records the production details reported by Claude during the Jupiter session. It distinguishes session observations from items that were not independently checked during the later audit.

## Production overview

The Jupiter Short was produced through a live Claude session connected to a local Blender installation and the FactFlix audio MCP tool. The session built a new Blender scene, generated Hindi narration, prepared a 2D mascot performance, created captions and sound design, and rendered an MP4.

### Production sequence

1. The project began with a topic brief and the supplied mascot artwork.
2. A reusable mascot rig was prepared before the video scene work.
3. Claude drafted the narration. The first take was reported as 37.97 seconds; the shorter second take was reported as 34.09 seconds.
4. Hindi narration was generated using the connected `factflix-audio` MCP action, described in the session as Gemini Schedar.
5. Speech and pause timing was analysed from the WAV.
6. A new Blender scene named `FF_Jupiter_Fall` was built procedurally.
7. The mascot, captions, overlays, camera animation, and sound design were added.
8. Blender rendered image frames and encoded the final MP4.

## Scene breakdown

| Approx. time | Scene | Visual approach described in the session |
| --- | --- | --- |
| 0–3.3 s | Jupiter from space | Procedural banded Jupiter, Great Red Spot, rim glow, star field, and a tiny falling human scale marker |
| 3.3–9.6 s | Cloud decks | Layered displaced cloud surfaces, procedural cloud sprites, and distance fog |
| 9.6–15 s | Great Red Spot | Large procedural storm surface and an Earth comparison visual |
| 15–22.2 s | Crushing depths | Darkening cloud layers, lightning flashes, and speed streaks |
| 22.2–27.5 s | Interior visualisation | Animated hydrogen-molecule visualisation transitioning toward a liquid-metal-like ribbon |
| 27.5–35 s | Final reveal | Pulled-back Jupiter with animated magnetic-field lines |

The interior sequence is a scientific visualisation, not a literal camera view of Jupiter's interior.

## Mascot system

The original production session report describes a flat 2D mascot assembled from supplied private artwork:

- The artwork was separated into 21 visual layers.
- A 23-bone rig was created.
- Eleven reusable actions were reported, including idle breathing, head tilt, looking, pointing, surprise, waving, falling, frightened, and struggling poses.
- The Jupiter performance combined pose functions with blinks, squash-and-stretch accents, and scene-responsive tinting.
- An open-mouth drawing and pointing-finger overlays were added for expression and gesture.

The character remained 2D. Some hidden artwork areas had to be reconstructed to allow separate movement of body parts. The additional mouth and finger drawings should be treated as new production artwork, not as elements present in the original mascot image.

**Privacy note:** the public Blender demo at `blender/scenes/Jupiter_Fall_Demo.blend` was prepared without the original mascot artwork. The mascot's source artwork and rig assets are not included in this repository.

The audit did not independently review the final MP4 animation, so the details above describe the session's build and inspection notes.

## Narration and captions

The voice action used was `lcl-factflix-audio-generate_hindi_voiceover`, described in the session as Gemini Schedar. The exact Gemini model identifier was not verified. The selected narration file was reported as:

`jupiter_fall_narration_v2.wav`

The WAV header was reported as 24 kHz, mono, 16-bit. A copy is included at `blender/audio/jupiter_fall_narration_v2.wav`.

English captions were built as Blender text objects. The session report says speech segments were detected using 20 ms RMS windows and pauses of at least 0.14 seconds. Caption cue timing was then assigned manually to phrase segments. This is phrase-level timing, not forced word alignment, and no Whisper transcription/alignment was used.

## Audio design

The session report says Python/NumPy generated the sound mix. Elements included atmospheric rumble, wind, storm ambience, whooshes, impacts, thunder, a heartbeat section, molecule effects, and a synthesised D-minor music bed. It reports that no external music or sound-effect recordings were used.

## Render settings reported

| Setting | Reported value |
| --- | --- |
| Blender | 5.3.0 |
| Render engine | EEVEE |
| Resolution | 1080 × 1920 |
| Frame rate | 30 FPS |
| Frame count | 1,050 |
| Duration | 35 seconds |
| Final render samples | 12 TAA samples (as set by the published scene-generation script) |
| Video | H.264 MP4 |
| Audio | AAC, 192 kbps |

The session report describes rendering JPEG frames followed by Blender sequencer encoding. It reports an output file named `jupiter_fall_FINAL.mp4` and an elapsed render time of approximately 30 minutes.

## Science and editorial verification notes

The production report explicitly says the research step used one web search that returned titles and URLs only; pages were not opened and the script's claims were not checked line by line against scientific sources. Therefore, this case study does **not** present the narration as independently fact-checked.

The report specifically flags the Great Red Spot comparison wording and the “Earth (size to scale)” label for review. Any future revision or reuse of this video should verify planetary dimensions and current Great Red Spot measurements against authoritative scientific sources before repeating those claims.

## Verification limits

The later audit did not watch or listen to the final MP4. It also did not independently verify every scene, audio level, or mascot movement by reviewing the finished video. The public Blender file has been uploaded to GitHub, but its internal contents have not been independently opened and checked in Blender as part of this repository update. The production details in this document are therefore attributed to the original session report rather than represented as a fresh independent QA pass.

## Files currently published in this repository

- `blender/scenes/Jupiter_Fall_Demo.blend` — mascot-free public showcase copy
- `blender/audio/jupiter_fall_narration_v2.wav` — companion narration audio
- `blender/scripts/03_jupiter_scenes.py`
- `screenshots/jupiter-final-visuals.jpg`
- `screenshots/jupiter-scene-breakdown.jpg`

The session report lists additional companion scripts, rig assets, render frames, and QA outputs, but those are not all present in the repository. This repository is consequently a showcase and partial project archive, not a fully reproducible Jupiter build.

## Watch

[Watch the published Jupiter Short on YouTube](https://youtube.com/shorts/4AmP5vV2qSw).
