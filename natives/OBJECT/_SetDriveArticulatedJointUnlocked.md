---
ns: OBJECT
aliases: ["_SET_JOINT_BROKEN"]
confidence: rage.tools estimate low
---
## _SET_DRIVE_ARTICULATED_JOINT_UNLOCKED

```c
// 0x1A909A105245CF7D
void _SET_DRIVE_ARTICULATED_JOINT_UNLOCKED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506700",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DRIVE_ARTICULATED_JOINT_UNLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity,joint) -> FUN_1445126d0: fragment inst vfunc +0x450 with zeros, joint checks, FUN_140b38f50(joint,0) releases the drive; ecogroupfracking calls it right before _UNLATCH_OBJECT_JOINT; sorts between SPEED_STRENGTH and SET_DRIVE_ARTICULATED_JOINT"
}
```
