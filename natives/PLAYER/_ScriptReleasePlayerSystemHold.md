---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SCRIPT_RELEASE_PLAYER_SYSTEM_HOLD

```c
// 0x1F8E421B2B0BE4E2
void _SCRIPT_RELEASE_PLAYER_SYSTEM_HOLD(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505EC0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SCRIPT_RELEASE_PLAYER_SYSTEM_HOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (keyHash) -> FUN_141dc5300(DAT_14a9ec928, 6, key, {}, 0) removes the calling script key from category 6 of the 7-category hold table (0xB715BE854CEFEE53/0x0A7E1E76CA3769B7 remove categories 0/1); callers pass a script hash (0x12169883) then DEACTIVATE_GOAL_CONTEXT"
}
```
