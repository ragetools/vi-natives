---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESTORE_PLAYER_TARGETING_DISTANCES

```c
// 0xEE166C178BAE6C3F
void _RESTORE_PLAYER_TARGETING_DISTANCES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505D50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESTORE_PLAYER_TARGETING_DISTANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_144512e10 writes (-1.0, -1.0) to +0x1464/+0x1468 of the player ped component +0x10c8 object that 0x05A8 and 0xE5D6 also reset; two calls in bankheistsetup with GET_BLIP_FROM_ENTITY; fields guessed; RESTORE_P keeps it after 0x5C6F (wave-3 _RESTORE_PED_METER)"
}
```
