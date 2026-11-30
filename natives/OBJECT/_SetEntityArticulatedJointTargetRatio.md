---
ns: OBJECT
aliases: ["_SET_ENTITY_ARTICULATED_JOINT_TARGET"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_ARTICULATED_JOINT_TARGET_RATIO

```c
// 0xD83F573FD2C90F1C
void _SET_ENTITY_ARTICULATED_JOINT_TARGET_RATIO(Entity p0, int p1, float p2);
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
 "estimate": "OBJECT::_SET_ENTITY_ARTICULATED_JOINT_TARGET_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity,joint,float) -> FUN_144512550: same joint checks as 0x4EC4, FUN_140b38ae0(e,joint,value,1) sets the drive target; scripts pass the same value as SET_DRIVE_ARTICULATED_JOINT's target just before it; sorts after that name"
}
```
