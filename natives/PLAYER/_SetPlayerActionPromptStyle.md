---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PROMPT_STYLE

```c
// 0x948B0AEE2B0AB789
void _SET_PLAYER_ACTION_PROMPT_STYLE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507AC0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PROMPT_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144511010 calls FUN_1436cfe30(action, int, hash) directly; one call (4, 0x4310E805) before 0x15233839FD942F2F(action, 1)"
}
```
