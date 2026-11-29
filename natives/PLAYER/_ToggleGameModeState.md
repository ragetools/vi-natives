---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TOGGLE_GAME_MODE_STATE

```c
// 0x644F42ECD6C19481
void _TOGGLE_GAME_MODE_STATE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045094E0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_TOGGLE_GAME_MODE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> thunk_FUN_1428eadb0 -> FUN_1428eadc0(DAT_147b943c8, bool); gamemodes only, values 0 or a stored byte; no decompile (Ghidra I/O errors) and no consumer read; sorts STOP_PLAYER_TELEPORT..UNLATCH_OBJECT_JOINT; guess"
}
```
