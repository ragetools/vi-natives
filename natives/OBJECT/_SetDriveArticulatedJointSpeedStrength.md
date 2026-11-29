---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH

```c
// 0xF5D69687CA910266
void _SET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045066A0",
 "calls": 224,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint, float >= 0, default 80): FUN_145218b70 writes joint +0x190, the field after 0x2DE7's; ANGLE < MAX(0x4EC4) < SPEED keeps address order; field meaning guessed"
}
```
