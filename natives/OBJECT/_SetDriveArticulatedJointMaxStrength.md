---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DRIVE_ARTICULATED_JOINT_MAX_STRENGTH

```c
// 0x4EC4A0C4EDAF53C4
void _SET_DRIVE_ARTICULATED_JOINT_MAX_STRENGTH(Entity p0, int p1, float p2);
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
 "estimate": "OBJECT::_SET_DRIVE_ARTICULATED_JOINT_MAX_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint, float): FUN_1445127c0 resolves CEntity, checks the joint is attached (FUN_14450d410) and not broken (FUN_144e25430), FUN_14450d440, then FUN_145218a50 writes the negated float to joint +0x188, the field before 0x2DE7's +0x18C and 0xF5D6's +0x190; ANGLE_STRENGTH < MAX < SPEED_STRENGTH as the earlier pass planned; field meaning guessed"
}
```
