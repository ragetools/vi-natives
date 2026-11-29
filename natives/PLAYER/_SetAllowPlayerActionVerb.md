---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_ALLOW_PLAYER_ACTION_VERB

```c
// 0xF4450B5400C2BB2D
void _SET_ALLOW_PLAYER_ACTION_VERB(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505F60",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_ALLOW_PLAYER_ACTION_VERB",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (verbHash) -> FUN_1436d73f0(player-action library DAT_14a9b3e18): get-or-add the hash in map +0x7C98, entry byte +4 = 1; literal 0x86466347 is also an action verb passed to 0xA484B343073ABC02; set once per script state; allow vs block not shown"
}
```
