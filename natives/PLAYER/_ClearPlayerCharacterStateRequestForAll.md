---
ns: PLAYER
aliases: ["_UNREGISTER_SCRIPT_REQUEST_FOR_ALL_PLAYERS"]
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_CHARACTER_STATE_REQUEST_FOR_ALL

```c
// 0x7BAA80094083D246
void _CLEAR_PLAYER_CHARACTER_STATE_REQUEST_FOR_ALL(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD630",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_CHARACTER_STATE_REQUEST_FOR_ALL",
 "estimate_confidence": "low",
 "estimate_evidence": "(slot 0..7, hash): visits every character record of DAT_14a94b7a8 (+0x150, stride 0x170) and removes this script's (slot, hash) request via FUN_141171240, the request map SET_ENTITY_VISIBLE/FREEZE use; all-characters form of 0xCCFB"
}
```
