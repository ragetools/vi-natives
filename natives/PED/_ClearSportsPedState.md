---
ns: PED
aliases: ["_CLEAR_PED_WEAPON_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_SPORTS_PED_STATE

```c
// 0x99C31C733F25BFC5
void _CLEAR_SPORTS_PED_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FC40",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Ped component: clears +0x230/+0x250, resets +0x270, an entity handle +0x2e0 and three -1.0 floats/vector; reaches 142da2380 shared with _SET_SPORTS_PED_FLAG; called by basketball, minigolf and next to _SET_SPORTS_PED_FLAG(ped,3,0) on cleanup. | blind second reading: _CLEAR_PED_SPORTS_TARGET"
}
```
