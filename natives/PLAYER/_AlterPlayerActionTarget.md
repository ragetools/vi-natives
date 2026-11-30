---
ns: PLAYER
aliases: ["_ALTER_PLAYER_ACTION_CLEAR_ALL_FLAGS"]
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_TARGET

```c
// 0xB15D6906AA057EBD
void _ALTER_PLAYER_ACTION_TARGET(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5);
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
 "rva": "0x044FC340",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "6-cell {action hash, entity, coords}: in the player-action library 0x14a9b3e18 finds the override record for (hash, target) at +0x7CB8 and zeroes its flags; script passes (0x5685CBC9, PLAYER_PED_ID()) on cleanup."
}
```
