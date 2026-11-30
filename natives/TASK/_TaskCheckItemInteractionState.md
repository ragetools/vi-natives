---
ns: TASK
aliases: ["_IS_PED_ITEM_INTERACTION_IN_RANGE"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_CHECK_ITEM_INTERACTION_STATE

```c
// 0xFE7761FB8EF77B8C
BOOL _TASK_CHECK_ITEM_INTERACTION_STATE(Ped p0, Any* criteria);
```

## Parameters
* **p0**:
* **criteria**:

## Return value

## Research
```json
{
 "rva": "0x044BCE90",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "ped's item interaction (144f3e9a0); tests phase +0xd8 against min/max, clip value against f2/f3, flag bits of the struct against interaction state +0x3f0 and CAN_START_ITEM_INTERACTION helper; scripts pass a zeroed 5-cell struct with flags=4",
 "estimate": "PED::_IS_PED_ITEM_INTERACTION_IN_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "bracket,confidence:low,order: 1444f7c20: ped component 144f3e9a0(ped, 0, -1), tests float +0xd8 inside [f0, f1] and 141a85900 (clip value) against f2/f3 of the script struct; sits between CAN_START_ITEM_INTERACTION and TASK_CLEAR_ITEM_INTERACTION"
}
```
