---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_CLEAR_LINKED_ENTITY

```c
// 0xBFA8DF38322848BE
void _ALTER_PLAYER_ACTION_CLEAR_LINKED_ENTITY(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5);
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
 "rva": "0x044FC4D0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_CLEAR_LINKED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1436d7620 resets the override record's target block at +0x00 (the block 0x88DE sets), hash-only variant FUN_1436d8320; one call (0x4D4533C1, tagged ped) at the end of a mission step."
}
```
