---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GROUP_FORMATION_ROLE

```c
// 0xE949B37B74251850
void _SET_GROUP_FORMATION_ROLE(Entity p0, int p1);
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
 "estimate_evidence": "confidence:low: (ped, int) -> 144be2f80: component 1403e6730 sub-object 1 +0x1030 = int; clubmeet passes 0 right after SET_PED_AS_GROUP_MEMBER; must sort after 0x868F/0x9027 and before SET_GROUP_FORMATION_SPACING; role word is the estimate's"
}
```
