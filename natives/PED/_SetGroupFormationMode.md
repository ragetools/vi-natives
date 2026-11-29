---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GROUP_FORMATION_MODE

```c
// 0x868F9DEF81AE7A46
void _SET_GROUP_FORMATION_MODE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6EA0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_GROUP_FORMATION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, int 0/1) -> 144be2fd0: 144bdf4e0 resolves the group (1459284d0 +0x1250), vfunc +0xD8 check then +0x198(int); called right after SET_GROUP_FORMATION / SET_GROUP_FORMATION_SPACING; between _SET_FORMATION_AUTO_ASSIGN_POSITION and SET_GROUP_FORMATION_SPACING"
}
```
