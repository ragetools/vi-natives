---
ns: PLAYER
aliases: ["_CLEAR_PLAYER_ACTION_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_COUNTER

```c
// 0xEE562930C77C6B6D
void _CLEAR_PLAYER_ACTION_COUNTER();
```

## Research
```json
{
 "rva": "0x044FD7C0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_COUNTER",
 "estimate_confidence": "low",
 "estimate_evidence": "(): finds active player action named 0x047008ED in library +0xB0 (SharedBy22) and zeroes its u16 +0x981; gamemodes picks it or 0xFCD4 on a flag; field meaning guessed"
}
```
