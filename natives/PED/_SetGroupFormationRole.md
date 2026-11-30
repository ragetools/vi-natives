---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GROUP_FORMATION_ROLE

```c
// 0xE949B37B74251850
void _SET_GROUP_FORMATION_ROLE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6F50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_GROUP_FORMATION_ROLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped's group component and its group entry, writes int +0x1030; clubmeet passes 0 right after each SET_PED_AS_GROUP_MEMBER."
}
```
