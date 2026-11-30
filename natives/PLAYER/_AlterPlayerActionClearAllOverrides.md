---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_CLEAR_ALL_OVERRIDES

```c
// 0xAE27153E35C785F7
void _ALTER_PLAYER_ACTION_CLEAR_ALL_OVERRIDES(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044FC3A0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_CLEAR_ALL_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "Same player-action library: FUN_1436d8700 deletes the whole override record for (hash, target), FUN_1436d87c0 the hash-only entry; script passes (0x0D8F68CC, empty target) on cleanup."
}
```
