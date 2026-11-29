---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PAUSED

```c
// 0x15233839FD942F2F
void _SET_PLAYER_ACTION_PAUSED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507300",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action,bool) -> FUN_145e53ae0: CPlayerAction flags +0x8c bit 28 = bool; set to 1 after 0x948B0AEE2B0AB789 and in cleanup paths"
}
```
