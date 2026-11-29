---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_CLEAR_ALL_FLAGS

```c
// 0xB15D6906AA057EBD
void _ALTER_PLAYER_ACTION_CLEAR_ALL_FLAGS(Any p0, Any p1, int p2, Any p3, Any p4, Any p5);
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
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_CLEAR_ALL_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (target{action hash, entity, coords}): player-action library DAT_14a9b3e18 (CPlayerAction): with a target, finds the 0xB0-byte override record for (hash, target) in +0x7CB8 and zeroes its flags +0x50 (FUN_1436d1c90), deleting it when empty (FUN_1436d7af0); with an empty target clears the hash entry in +0x7CD0 (FUN_1436d84e0); scripts pass (0x5685CBC9, PLAYER_PED_ID()); one family o"
}
```
