---
ns: OBJECT
aliases: ["_GET_MOVABLE_JOINT_STATE"]
confidence: rage.tools estimate low
---
## _GET_LOCKABLE_JOINT_STATE

```c
// 0x1E2C169EA3892D5A
Hash _GET_LOCKABLE_JOINT_STATE(Entity p0, int p1);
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
 "estimate": "OBJECT::_GET_LOCKABLE_JOINT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445178a0 validates the object joint and returns the part byte +0x8C (FUN_142064d00) or 0xFF; script loops joints 0..7 with 0x36281907 and picks one whose state is 0"
}
```
