---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SQUAD_FORMATION_ACTIVE

```c
// 0xD4CD8999683B8ADE
void _SET_SQUAD_FORMATION_ACTIVE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB770",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_SQUAD_FORMATION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group,bool): FUN_144bdf4a0 -> group object (FUN_1459284d0) +0x1250 -> vfunc +0x100(b); scripts pass groups from _CREATE_PED_GROUP_WITH_FORMATION with 0, right before SET_GROUP_FORMATION; sorts in the SET_S run before _SET_STAMINA_*; meaning a guess"
}
```
