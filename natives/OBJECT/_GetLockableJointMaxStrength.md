---
ns: OBJECT
aliases: ["_GET_MOVABLE_JOINT_MAX_STRENGTH"]
confidence: rage.tools estimate low
---
## _GET_LOCKABLE_JOINT_MAX_STRENGTH

```c
// 0xCDAED99FBCB2B2F2
float _GET_LOCKABLE_JOINT_MAX_STRENGTH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FFF00",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_LOCKABLE_JOINT_MAX_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517900 validates the object joint (shared with _LATCH_OBJECT_JOINT) and returns abs(joint +0x188); script raises it to 40 with 0x4EC4A0C4EDAF53C4 when below 40 right after _UNLATCH_OBJECT_JOINT"
}
```
