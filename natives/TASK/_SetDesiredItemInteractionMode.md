---
ns: TASK
aliases: ["_SET_CURRENT_ITEM_INTERACTION_MODE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_DESIRED_ITEM_INTERACTION_MODE

```c
// 0x40E8B892FB88FC97
void _SET_DESIRED_ITEM_INTERACTION_MODE(Ped p0, int mode, BOOL p2);
```

## Parameters
* **p0**:
* **mode**:
* **p2**:

## Research
```json
{
 "rva": "0x044C2CF0",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Finds the ped's item-interaction task through the helper _START_ITEM_INTERACTION/_SET_ITEM_INTERACTION_HASH use, writes +0x568 = mode, +0x580 = bool*2, +0x59c = -1.0; scripts pass (playerPed, 1 or 2, 0) beside carriable struggle checks | third blind reading agrees: _SET_DESIRED_ITEM_INTERACTION_MODE"
}
```
