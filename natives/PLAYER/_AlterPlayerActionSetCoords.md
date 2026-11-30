---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _ALTER_PLAYER_ACTION_SET_COORDS

```c
// 0x1371DE4D38730410
void _ALTER_PLAYER_ACTION_SET_COORDS(int p0, Any p1, Any p2, Any p3, Any p4, Any p5, Vector3 p6);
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
 "rva": "0x044FC5B0",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(action target, Vector3): FUN_1436d7700 finds or creates the override record for (hash, target) in library +0x7CB8 and stores the vector at +0x40; story000 passes a bone position offset; sits between _SET_CONTEXT and _SET_FLAG of the same family",
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (target, Vector3): FUN_1436d7700 finds or creates the record and stores the vector at +0x40 (FUN_140626730); scripts pass a position from a helper right after creating a player action for that hash"
}
```
