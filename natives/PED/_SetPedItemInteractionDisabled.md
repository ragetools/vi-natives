---
ns: PED
aliases: ["_SET_PED_TASK_ITEM_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_ITEM_INTERACTION_DISABLED

```c
// 0x255D8C0D2A8AA6A7
void _SET_PED_ITEM_INTERACTION_DISABLED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04C16D20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Finds the ped's item-interaction task (140d6b730, shared with _START_ITEM_INTERACTION and the phone natives) and sets bit 24 of +0x500 to the bool; clubvideo sets it with several SET_PED_CONFIG_FLAGs on entry and clears it on exit. | blind second reading: _SET_PED_ITEM_INTERACTION_FLAG"
}
```
