---
ns: PLAYER
aliases: ["_IS_FLAG_SET_IN_GAME_STATE"]
confidence: rage.tools estimate low
---
## _IS_GAME_STATE_FLAG_SET

```c
// 0x81CF99FFBB51FFFD
BOOL _IS_GAME_STATE_FLAG_SET();
```

## Return value

## Research
```json
{
 "rva": "0x04502BD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_GAME_STATE_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144515ce0 returns byte +0x17a of global object DAT_147b943c8; gamemodes compares it with a cached flag and calls setter 0x644F42ECD6C19481 when they differ; what the flag means is unknown"
}
```
