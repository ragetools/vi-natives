---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_MOVABLE_JOINT_STATE

```c
// 0x1E2C169EA3892D5A
unsigned int _GET_MOVABLE_JOINT_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FFF70",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_MOVABLE_JOINT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, joint) -> u8: FUN_1445178a0 validates the joint, FUN_142064d00 returns part (FUN_1405d54b0) +0x8C or 0xFF; scripts loop joints 0..7 with 0x3628 and pick one whose value is 0 or 2"
}
```
