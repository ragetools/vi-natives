---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_TARGETABILITY_OF_ENTITY

```c
// 0xE62D59D72E80E65E
void _SET_PLAYER_TARGETABILITY_OF_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508500",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_TARGETABILITY_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity CEntity, int 0..2) -> FUN_1445101b0 -> FUN_144118840: creates entity component 0x3B if missing (FUN_14052a0c0) and writes the mode to +0xf0; a value > 2 writes 3 (default) via FUN_1441188b0; scripts pass 0 for peds given combat style mods beside REGISTER_TARGET; what the mode governs is a guess; must sort before SET_PLAYER_TARGETING_MODE (0x4508580)"
}
```
