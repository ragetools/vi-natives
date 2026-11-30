---
ns: PLAYER
aliases: ["_0xBDC33D7F6BA9DD3A"]
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_SCRIPT_SET

```c
// 0xBDC33D7F6BA9DD3A
void _CLEAR_PLAYER_SCRIPT_SET(int player, int index);
```

## Parameters
* **player**:
* **index**:

## Research
```json
{
 "rva": "0x044FECB0",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_SCRIPT_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "If the calling script thread is valid, resolves player (shared with GET_TIME_SINCE_LAST_DEATH) and empties its hash set at +0x18+index*0x10 under a lock; per-player twin of 0xA5DA8EB6B033F543"
}
```
