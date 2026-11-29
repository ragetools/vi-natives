---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_POSITION

```c
// 0x8D49840EF45D8215
void _SET_ANIMPOSTFX_POSITION(int p0, Vector3 p1, float p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C12500",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (postfx hash, vector, float, BOOL x4) -> FUN_140b2bdb0 (same FUN_1428dfcd0 check and DAT_14ab76158 lock as the postfx setters); call sites pass an entity position and an intensity 1-dist(cam,entity) clamped, or a volume centre with lerp(25,75): a positioned postfx; bracket SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT..SET_BINK_MOVIE_AUDIO_FRONTEND"
}
```
