---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_GAMEPLAY_STATE_MODE

```c
// 0xDDB8A43E03C55389
void _SET_GAMEPLAY_STATE_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90730",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_GAMEPLAY_STATE_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 0..4) -> void: 14194c160 stores it in global 0x149df79e8, read by several systems (140affca0 compares 4); shared sets 1 on death beside _SET_PLAYER_STATE_DEAD, 2 on arrest (0x2935D83F \"arrest\") beside _SET_PLAYER_STATE_ARRESTED, 3/4 by cause, 0 on respawn beside _SET_PLAYER_STATE_PLAYING; 141648670 resets it; after SET_GAME_PAUSED"
}
```
