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
 "estimate_evidence": "confidence:low: (entity, joint, float >= 0, default 500): FUN_1405d3ec0 writes joint +0x18C; siblings: 0x4EC4 writes -value to +0x188 (raised to 40 when 0xCDAE reads < 40), 0xF5D6 writes +0x190 (default 80); the family sorts before 0x40BA = SET_DRIVE_ARTICULATED_JOINT, so it takes that prefix; which joint field is which (angle/speed strength vs force/speed) is a guess"
}
```
