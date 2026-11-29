---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_JOINT_BROKEN

```c
// 0x1A909A105245CF7D
void _SET_JOINT_BROKEN(Entity p0, int p1);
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
 "estimate": "OBJECT::_SET_JOINT_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,boneIndex) -> FUN_1445126d0: unless FUN_14450d410 says the joint is already free, FUN_14450d440 (object: +0x305 |= 0x10) and FUN_1457c16e0 (fragment joint via FUN_144e25680, breaks it); scripts call it right before _UNLATCH_OBJECT_JOINT on the same bone"
}
```
