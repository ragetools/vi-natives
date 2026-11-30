---
ns: NETWORK
aliases: ["_IS_PLAYER_SWITCH_ALLOWED"]
confidence: rage.tools estimate low
---
## _IS_PLAYER_ONLINE

```c
// 0x46FD9602CCD0A14E
BOOL _IS_PLAYER_ONLINE();
```

## Return value

## Research
```json
{
 "rva": "0x0445FDB0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "NETWORK::_IS_PLAYER_ONLINE",
 "estimate_confidence": "low",
 "estimate_evidence": "()->bool: returns global byte 14aa552d0; gamemodes waits (returns -2) until it is true and skips a respawn-at-player step when false; sorts just before IS_PLAYER_SWITCH_IN_PROGRESS; meaning guessed"
}
```
