---
ns: PED
aliases: ["_SET_GROUP_FORMATION_MODE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_FORMATION_MODE

```c
// 0x868F9DEF81AE7A46
void _SET_FORMATION_MODE(Entity p0, int p1);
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
 "evidence": "Resolves the group's formation object (+0x1250, as _SET_FORMATION_AUTO_ASSIGN_POSITION) and calls its vfunc +0x198 with the int; scripts call it with 0/1 right after SET_GROUP_FORMATION. | blind second reading: _SET_FORMATION_SLOT_MODE"
}
```
