---
ns: OBJECT
aliases: ["_SET_DRIVE_ARTICULATED_JOINT_MAX_STRENGTH"]
confidence: rage.tools estimate low
---
## _SET_DRIVE_ARTICULATED_JOINT_MAX_TORQUE

```c
// 0x4EC4A0C4EDAF53C4
void _SET_DRIVE_ARTICULATED_JOINT_MAX_TORQUE(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04506640",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DRIVE_ARTICULATED_JOINT_MAX_TORQUE",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity,joint,float) -> FUN_1445127c0: same joint checks, stores -value at joint +0x188 (sign-bit flip); scripts raise it to 40 when getter 0xCDAE reads < 40; between angle (+0x18C) and speed (+0x190) strength setters"
}
```
