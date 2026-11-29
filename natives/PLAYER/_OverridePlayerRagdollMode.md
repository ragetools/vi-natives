---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_PLAYER_RAGDOLL_MODE

```c
// 0xFB9613A8A15AECAF
void _OVERRIDE_PLAYER_RAGDOLL_MODE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504240",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_PLAYER_RAGDOLL_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, int) -> void: FUN_144514e20 writes the int to player ped component (FUN_144da6540) +0xc0c; scripts set it beside SET_RAGDOLL_BLOCKING_FLAGS and SET_PED_CONFIG_FLAG in the wheelchair escape; field meaning guessed; after 0x924B, before 0xD7A5"
}
```
