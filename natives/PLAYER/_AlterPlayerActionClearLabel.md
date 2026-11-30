---
ns: PLAYER
aliases: ["_ADD_TARGET_FOR_PLAYER_ACTION_HASH"]
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_CLEAR_LABEL

```c
// 0x9CC36EC490BF8052
void _ALTER_PLAYER_ACTION_CLEAR_LABEL(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5);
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
 "rva": "0x044FC470",
 "calls": 11,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_CLEAR_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "6-cell {hash, entity, coords}: an empty target erases the hash's record from library map 0x14a9b3e18+0x7CD0 (freeing it), else builds a target descriptor and calls FUN_1436d7ee0; scripts call it with vehicle/ped targets during cleanup."
}
```
