---
ns: PLAYER
confidence: rage.tools estimate low
---
## _READY_PED_FOR_PLAYER

```c
// 0xD8D8F1CE7E5BC02B
void _READY_PED_FOR_PLAYER(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04504830",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_READY_PED_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed) -> void: FUN_14284ea50 compares the local player ([0x14ab56e38]) and ped positions, runs FUN_14284eb40 on both when close, then FUN_142f85410(FUN_140e34740(player, 1), 0x23); one call right after creating a persistent character's ped; purpose unknown; conflicts with the wave-3 low name of 0x10117 that follows (_QUERY_SCRIPT_AREA_AT_COORDS)"
}
```
