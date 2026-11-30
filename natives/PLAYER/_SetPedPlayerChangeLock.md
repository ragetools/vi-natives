---
ns: PLAYER
aliases: ["_SET_PED_FREEROAM_INTRO_FLAG"]
confidence: rage.tools estimate low
---
## _SET_PED_PLAYER_CHANGE_LOCK

```c
// 0xACD35AD2F75B0765
void _SET_PED_PLAYER_CHANGE_LOCK(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3A00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PED_PLAYER_CHANGE_LOCK",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444eda90: player singleton (shared with _CHANGE_PLAYER_TO_PED) byte +0xd0 = bool; one call in hangoutpartnerfreeroamintro after placing the partner ped; meaning a guess, named to keep local order"
}
```
