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
 "estimate_evidence": "FUN_14450f5a0: writes toggle to byte +0x17a of singleton 0x147b943c8 (read back by 0x81CF99FFBB51FFFD); on true saves global 0x148528166 into +0x17b and sets it. gamemodes.cs toggles it when its state differs; meaning of the state unknown."
}
```
