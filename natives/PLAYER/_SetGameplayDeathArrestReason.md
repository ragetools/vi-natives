---
ns: PLAYER
aliases: ["_SET_GAMEPLAY_STATE_MODE"]
confidence: rage.tools estimate low
---
## _SET_GAMEPLAY_DEATH_ARREST_REASON

```c
// 0xDDB8A43E03C55389
void _SET_GAMEPLAY_DEATH_ARREST_REASON(int p0);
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
 "estimate": "PLAYER::_SET_GAMEPLAY_DEATH_ARREST_REASON",
 "estimate_confidence": "low",
 "estimate_evidence": "1457e1c60 stores the int in global 0x149df79e8 read by several systems; shared sets 1 beside _SET_PLAYER_STATE_DEAD on death and 3 or 4 (arrest) when the player is being arrested"
}
```
