---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _PED_SET_INTERACTED_WITH_PLAYER

```c
// 0xCA84E292EA0B8CD3
void _PED_SET_INTERACTED_WITH_PLAYER(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD30F0",
 "calls": 433,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "raised on a pair: FUN_144be61c0 -> FUN_140733e00(intel FUN_144f3aef0 +0x4a8, type, player, now) stores a timestamp per (player, type); the shipped _GET_PED_HAS_INTERACTED_WITH_PLAYER (FUN_142145800) reads that same +0x4a8 table (ped, player, type, window), as PED_SET_SIMPLE_PLAYER_MEMORY / _GET_PED_HAS_SIMPLE_PLAYER_MEMORY_CHANGED pair on the simple table; args (ped, GET_PLAYER_INDEX(), type 6/7/3"
}
```
