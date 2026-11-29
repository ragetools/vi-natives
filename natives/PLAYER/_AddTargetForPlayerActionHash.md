---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_TARGET_FOR_PLAYER_ACTION_HASH

```c
// 0x9CC36EC490BF8052
void _ADD_TARGET_FOR_PLAYER_ACTION_HASH(Any p0, Any p1, int p2, Any p3, Any p4, Any p5);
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
 "estimate": "PLAYER::_ADD_TARGET_FOR_PLAYER_ACTION_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 6-cell struct {hash f_0 (0xF0A64772), entity f_4, coords f_20}: all-zero target -> FUN_1436d8610 erases the hash from the player-action library DAT_14a9b3e18 map +0x7CD0, else builds an entity (FUN_140350170) or position target and stores it under the hash (FUN_1436d7ee0, map +0x7CB8); what the hash keys is unknown"
}
```
