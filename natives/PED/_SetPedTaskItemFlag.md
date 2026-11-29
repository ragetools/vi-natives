---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TASK_ITEM_FLAG

```c
// 0x255D8C0D2A8AA6A7
void _SET_PED_TASK_ITEM_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16D20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TASK_ITEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> ped task 0x162 (140d6b730, primary or secondary tree) whose item (+0xd0, +0x1e0) passes 1452fec40: bit 24 of +0x500 = bool; called on the player ped with SET_PED_CONFIG_FLAG 194/229/652/227 toggled the same way; bracket not ordered"
}
```
