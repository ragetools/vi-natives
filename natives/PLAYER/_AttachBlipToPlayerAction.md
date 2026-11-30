---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ATTACH_BLIP_TO_PLAYER_ACTION

```c
// 0xD53B89EF900F8F54
void _ATTACH_BLIP_TO_PLAYER_ACTION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FCB50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ATTACH_BLIP_TO_PLAYER_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, blip): local player component (shared with SET_WAYPOINT_OFF) -> record by hash (FUN_142823ac0) -> appends the blip id to its int list if absent; script passes (hash, blip) after _FIND_BLIP_LOCATION; record kind guessed"
}
```
