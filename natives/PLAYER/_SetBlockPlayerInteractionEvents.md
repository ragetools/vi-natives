---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_BLOCK_PLAYER_INTERACTION_EVENTS

```c
// 0xE51744387071BD00
void _SET_BLOCK_PLAYER_INTERACTION_EVENTS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045062B0",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_BLOCK_PLAYER_INTERACTION_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_144512970 writes DAT_149E24F68 (next to the interactive-focus pools DAT_149e24f58/f60); readers FUN_1459365c0 and FUN_1405321d0 skip their player handling through manager FUN_14161fd90 while it is set; scripts set it 1/0 with 0xA9E4 0/1; meaning guessed; between SET_AMBIENT_SPAWN_GROUP_* and SET_DATA_RECORD_ENABLED"
}
```
