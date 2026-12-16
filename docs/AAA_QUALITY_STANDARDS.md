# 🎮 AAA Game Quality Standards (بمعايير جينشن إمباكت)

This document defines the **quality bar** every generated game must clear before being called "AAA-feel".
Use it as the mandatory review checklist for the coding agent and for human reviewers.

---

## 1. Visual & Rendering Bar (الرسم)

| Requirement | Target | Verification |
|---|---|---|
| Art direction lock | One coherent palette + light model per game (e.g. cel-shaded anime or PBR stylized) | Art bible file exists & referenced in engine code |
| Character shaders | Cel-shaded / stylized (ramp shading, rim light, face shading map) — never raw PBR default on characters | Shader config committed, screenshots in PR |
| Post-processing stack | Bloom (energy VFX), vignette, color grading LUT, optional DOF | PostFX volume enabled in scene |
| Lighting | ≥1 directional + ambient/hemisphere + rim lighting on heroes | Light rig file present |
| Consistent scale | Character ~1.75–1.85 u, door ~2.2 u, road ~8 u | Scale sheet in `agent_skills/engine_context` |

## 2. Game-Feel Bar (الإحساس بالتحكم) — *the secret sauce of Genshin*

| Rule | Target |
|---|---|
| Input → response latency | ≤ 100 ms visible reaction (jump, dash, attack cancel) |
| Camera | Smooth follow with damping; no snapping; FOV 50–75 |
| Locomotion | Acceleration/deceleration curves, not instant velocity; walk→run blend ≥ 0.15 s |
| Combat | Hit-stop 60–120 ms on impact, camera shake ≤ 0.3 amplitude, slash VFX aligned to hit frame |
| Feedback loop | Every player action gets ≤ 2 frames of anticipation + ≤ 4 frames of reaction |

## 3. World & Environment (العالم المفتوح)

- Seamless playable zone ≥ 200×200 m with landmarks visible from spawn.
- Skybox + day-night tint gradient; wind-blown foliage shader on grass/trees.
- Traversal: dash + glide/jump always available; climbing on sloped surfaces.

## 4. Character & Motion Quality

- Rig: humanoid Mixamo-compatible skeleton, ≥ 52 bones, root-motion supported.
- Animation set minimum: idle / walk / run / jump / attack combo (3) / hit-react / skill cast / death.
- Anime face: eye-tracking rig target (head aim at camera during idle dialogue).

## 5. Audio Bar

- ≥ 4-layer adaptive music (explore → combat transition ≤ 1.5 s crossfade).
- UI sounds for: click, confirm, cancel, reward, level-up.
- Footstep variation ≥ 3 surfaces (grass / stone / wood).

## 6. UI/UX Bar

- Title screen → gameplay in ≤ 3 interactions.
- Font: single localized font family, no fallback tofu glyphs.
- Every destructive action confirmable; no dead-end screens.

## 7. Performance Bar

| Platform target | Budget |
|---|---|
| Draw calls | < 2,500 |
| Triangle count (visible) | < 1.5 M |
| Frame time | 16.6 ms (60 fps) on mid-range GPU |

## 8. Mandatory review gate

A PR is **not AAA-ready** until a reviewer (or the agent) fills:

```
Art direction locked:        [ ]
Game-feel checklist passed: [ ]
Performance budget met:      [ ]
Audio layers present:        [ ]
UI pass complete:            [ ]
```

The GitHub workflow `.github/workflows/game-quality.yml` enforces the structural part automatically.
