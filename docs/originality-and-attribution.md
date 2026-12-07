# Originality, Upstream Inspiration, and Attribution

FactFlix AI Studio uses an existing Faceless Shorts Claude skill as one source of creative guidance. The project should be understood as a customised production workflow built around that guidance—not as a claim that the upstream skill itself was created by FactFlix.

## Relationship to the Faceless Shorts skill

The skill was invoked during the Jupiter production as guidance for short-form storytelling and visual quality. The session audit describes conventions such as:

- A strong opening hook, escalation, reveal, and concise closing line.
- Vertical short-form video framing.
- A short-form runtime target.
- Visual review through contact sheets and scene checks.

The Jupiter production did **not** use the skill's bundled rendering pipeline, according to the session report. That pipeline was described as using Kokoro voice generation, Whisper-based word timing, Three.js, headless Chrome capture, and FFmpeg.

## FactFlix adaptations and project-specific work

The Jupiter workflow instead used or developed the following project-specific elements:

| Area | FactFlix implementation reported for Jupiter |
| --- | --- |
| Narration | Hindi narration through a Gemini Schedar voice action exposed by the FactFlix audio MCP tool |
| Captions | English captions over Hindi narration, with phrase-level timing assigned manually |
| Visual production | Procedural Blender 5.3 / EEVEE scene production rather than the skill's Three.js/headless-Chrome render path |
| Character identity | The user's supplied recurring 2D mascot artwork, separated into layers and rigged for animation |
| Science visualisation | Topic-specific procedural environments and explanatory visual elements |
| Audio finishing | Python/NumPy-generated sound design and a synthesised music bed |
| Production direction | FactFlix-specific creative requirements, including retaining the mascot as 2D and combining it with 3D environments |

These are workflow adaptations and integrations. They do not mean that every underlying tool, library, or technique is original to FactFlix.

## Authorship and AI assistance

The Jupiter session report says the production scripts were written by Claude under the user's creative direction. The user's contributions include the project concept and direction, mascot artwork, tool setup/integration decisions, channel identity, and approval of creative choices.

The code should therefore be described as **AI-assisted production code**, not inaccurately presented as entirely hand-written by the repository maintainer. The exact authorship and licensing status of individual AI-generated files has not been legally assessed.

## Upstream skill source and redistribution status

The audit could inspect an extracted Faceless Shorts skill copy in its workspace, but could not inspect the user's original ZIP or establish that the extracted copy was byte-identical to it.

The audit did not find a source URL, identifiable author, repository/version metadata, or a clear licence granting redistribution of the complete skill package. Its README reportedly says the code, stories, drawings, and sound are original and free to use in videos. That wording does not, by itself, clearly grant permission to redistribute the skill files or modified copies.

**For that reason, this repository does not bundle the original Faceless Shorts ZIP or its extracted files.** Before adding a link or formal credit, identify the exact source from which the skill was obtained and check its current licence and attribution requirements. If redistribution permission is not explicit, keep the skill separate and describe the integration at a high level.

## Third-party components

The session audit mentioned these third-party components or notices in the extracted skill copy:

- Three.js, with an MIT notice reportedly included in the inspected copy.
- Inter font, reported as SIL Open Font License 1.1.
- Kokoro-82M, reported as Apache-2.0, used through kokoro-onnx, reported as MIT.
- faster-whisper, Whisper small.en, NumPy, and SciPy.

Those dependencies were listed in the upstream skill audit; they were not all used in the Jupiter rendering pipeline. The Jupiter session report says its Blender scenes were procedural and did not use imported BlenderKit or ambientCG models or textures.

The audit could not verify licence details for every bundled font or establish the upstream skill's complete redistribution terms. Do not treat this list as a complete legal clearance.

## Attribution policy for this repository

- Credit upstream projects when their exact identity and applicable licence are confirmed.
- Preserve third-party licence and copyright notices when redistributing covered components.
- Do not repackage the upstream Faceless Shorts ZIP without clear redistribution permission.
- Clearly identify AI-assisted code and externally sourced components.
- Do not claim ownership of third-party software, models, fonts, or the upstream skill.

This document is a technical provenance note, not legal advice. The upstream source and licence should be confirmed before any redistribution.
