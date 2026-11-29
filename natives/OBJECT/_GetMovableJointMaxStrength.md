---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_MOVABLE_JOINT_MAX_STRENGTH

```c
// 0xCDAED99FBCB2B2F2
float _GET_MOVABLE_JOINT_MAX_STRENGTH(Entity p0, int p1);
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
 "estimate": "OBJECT::_GET_MOVABLE_JOINT_MAX_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint) -> float: FUN_144517900 validates the joint (FUN_14450d4a0) and FUN_1438fdac0 returns abs(joint +0x188) (0 if broken), the field 0x4EC4A0C4EDAF53C4 writes; scripts raise it to 40 with 0x4EC4 when below 40; OBJECT_JOINT would sort past GET_NUM_MODELS, word forced"
}
```
