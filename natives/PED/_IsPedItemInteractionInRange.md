---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_ITEM_INTERACTION_IN_RANGE

```c
// 0xFE7761FB8EF77B8C
BOOL _IS_PED_ITEM_INTERACTION_IN_RANGE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BCE90",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_ITEM_INTERACTION_IN_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "bracket,confidence:low,order: 1444f7c20: ped component 144f3e9a0(ped, 0, -1), tests float +0xd8 inside [f0, f1] and 141a85900 (clip value) against f2/f3 of the script struct; sits between CAN_START_ITEM_INTERACTION and TASK_CLEAR_ITEM_INTERACTION"
}
```
