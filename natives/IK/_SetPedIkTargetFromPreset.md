---
ns: IK
aliases: ["_UPDATE_PED_SELECTOR_PICK"]
confidence: rage.tools estimate low
---
## _SET_PED_IK_TARGET_FROM_PRESET

```c
// 0x76570C38C86DF1F3
void _SET_PED_IK_TARGET_FROM_PRESET(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17DC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "IK::_SET_PED_IK_TARGET_FROM_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up a record by the int (1424bc6d0), builds a 0x130-byte request applied to a ped component at priority 0x8000; gamemodes passes an entry from its selector list, else calls 0x9969 (clear)"
}
```
