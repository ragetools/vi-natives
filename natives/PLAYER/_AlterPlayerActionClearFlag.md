---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_CLEAR_FLAG

```c
// 0x00E281C3F67257A4
void _ALTER_PLAYER_ACTION_CLEAR_FLAG(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044FC400",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_CLEAR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Clears the given bits of the override record's +0x50 flags (FUN_1436d7a00, hash-only FUN_1436d8420); script calls (target, 4) in the branch opposite 0x8E837F46 (target, 4, 0) which sets them."
}
```
