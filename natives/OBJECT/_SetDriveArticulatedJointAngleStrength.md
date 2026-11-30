---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DRIVE_ARTICULATED_JOINT_ANGLE_STRENGTH

```c
// 0x2DE77B7763A8DBB0
void _SET_DRIVE_ARTICULATED_JOINT_ANGLE_STRENGTH(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045065E0",
 "calls": 222,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DRIVE_ARTICULATED_JOINT_ANGLE_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity,joint,float>=0) -> FUN_144512850: joint checks then 1-dof joint +0x18C = value; scripts default 500 next to 0xF5D6 (default 80) before SET_DRIVE_ARTICULATED_JOINT (0x40BA); RAGE muscle angle strength; sorts before that name by prefix rule"
}
```
