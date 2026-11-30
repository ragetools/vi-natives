---
ns: MISC
aliases: ["_INFORM_PED_OF_POSITION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HIT_POOL_CUE_BALL

```c
// 0x18CF65CAE4C1D544
void _HIT_POOL_CUE_BALL(int table, float angle, float power, float spin, Ped p4);
```

## Parameters
* **table**:
* **angle**:
* **power**:
* **spin**:
* **p4**:

## Research
```json
{
 "rva": "0x03E891B0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "Finds the id in the table list shared with _SET_POOL_BALL_POSITION/_GET_POCKET_POSITION_ON_POOL_TABLE, resets it, scales a vector by 1000 and stores the shot (two values + vector + ped-is-player); script computes an angle in degrees first. | third blind reading agrees: _HIT_POOL_CUE_BALL"
}
```
