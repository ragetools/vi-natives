---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ARE_ANY_RECENT_PLAYER_TARGETS_DOWN

```c
// 0xCE3B788D5B3C6F40
BOOL _ARE_ANY_RECENT_PLAYER_TARGETS_DOWN(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FC8B0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_ARE_ANY_RECENT_PLAYER_TARGETS_DOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> bool: local player ped component +0x10E0 holds a list of entity refs (+0x20, count +0x28); true when one resolves, is flagged/dead by FUN_1452b2cb0 (+0x180 or FUN_1404a60b0) and its float +0x48 > 0; scripts gate an effect on it with 0xC6083B9EAAA46238 and 0x15FA506FF1BA23FF; meaning guessed, sorts before ARE_VEHICLE_PROP_SETS_LOADED"
}
```
