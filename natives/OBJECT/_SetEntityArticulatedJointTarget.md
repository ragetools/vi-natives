---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ENTITY_ARTICULATED_JOINT_TARGET

```c
// 0xD83F573FD2C90F1C
void _SET_ENTITY_ARTICULATED_JOINT_TARGET(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045067D0",
 "calls": 69,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ENTITY_ARTICULATED_JOINT_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (entity, joint, float): FUN_144512550 resolves CEntity, same joint checks as 0x4EC4, FUN_140b38ae0(e,joint,value,1) sets the drive target (vehicles: component flag 0x10 at +0x5C), objects (type 4) also refresh FUN_1420738a0; scripts call it last after _UNLATCH_OBJECT_JOINT and the two strength setters with the target ratio, and (e, joint, 0) to close; must sort after SET_DRIV"
}
```
