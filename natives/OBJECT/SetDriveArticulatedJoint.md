---
ns: OBJECT
confidence: rage.tools estimate medium
---
## SET_DRIVE_ARTICULATED_JOINT

```c
// 0x40BAB5B3BF4A5426
void SET_DRIVE_ARTICULATED_JOINT(Entity p0, BOOL p1, int p2, float p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04506760",
 "calls": 153,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "OBJECT::SET_DRIVE_ARTICULATED_JOINT",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: GTA V OBJECT::SET_DRIVE_ARTICULATED_JOINT(Object, BOOL toggle, int joint) has the same first three arguments in the same order; GTA VI adds two floats (target, speed: scripts pass the ratio just given to 0xD83F and 0.05). Handler: CDynamicEntity (types 2-4), FUN_14450d4a0 joint check, component FUN_1450bb780: true stores (target, speed) for the joint (FUN_143be5290), false removes "
}
```
