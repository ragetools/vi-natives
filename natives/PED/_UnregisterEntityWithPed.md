---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNREGISTER_ENTITY_WITH_PED

```c
// 0xF2BC1ABE7FE3E12A
void _UNREGISTER_ENTITY_WITH_PED(Ped p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC930",
 "calls": 230,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_145bf56b0 finds the entity in the ref list +0x194/+0x198 of ped component 0x40, releases the ref (look-at code shared with TASK_LOOK_AT_ENTITY) and compacts the list. Scripts call it on the player ped with a tagged ped after a facing check. | third blind reading agrees: _UNREGISTER_PED_RESPONSE_TO_ENTITY"
}
```
