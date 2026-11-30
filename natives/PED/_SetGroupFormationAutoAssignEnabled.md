---
ns: PED
aliases: ["_SET_SQUAD_FORMATION_ACTIVE"]
confidence: rage.tools estimate low
---
## _SET_GROUP_FORMATION_AUTO_ASSIGN_ENABLED

```c
// 0xD4CD8999683B8ADE
void _SET_GROUP_FORMATION_AUTO_ASSIGN_ENABLED(Entity p0, BOOL p1);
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
 "estimate": "PED::_SET_GROUP_FORMATION_AUTO_ASSIGN_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf4a0: group object (FUN_1459284d0, shared with SET_GROUP_FORMATION and REMOVE_GROUP) +0x1250 formation object, vfunc +0x100(bool). Scripts call it on a new group right before SET_GROUP_FORMATION."
}
```
