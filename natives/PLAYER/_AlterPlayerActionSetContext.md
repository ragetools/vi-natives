---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_CONTEXT

```c
// 0x68F80E1C8592CDC2
void _ALTER_PLAYER_ACTION_SET_CONTEXT(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5, Any* p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044FC530",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "6-cell action target {hash, entity, coords} + 3 packed ints: finds or creates the player-action library (DAT_14a9b3e18) override record and writes +0x54/+0x58/+0x5C; hash-only path FUN_1436d85a0; one call (0,0,hash). Field role guessed; sorts with the ALTER_PLAYER_ACTION_* family"
}
```
