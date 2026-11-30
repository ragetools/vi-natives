---
ns: PLAYER
aliases: ["TRY_GET_PLAYER_CHARACTER_POSITION"]
confidence: rage.tools estimate low
---
## _SAVE_GET_PLAYER_ANCHOR_ENTITY

```c
// 0x96B4308CDB2AFE46
Entity _SAVE_GET_PLAYER_ANCHOR_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x04461C00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_SAVE_GET_PLAYER_ANCHOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes the player ped (14ab56e38 +0x9c) and returns the entity handle at +0x10 of its component +0x2e40 (null when absent); story000 stores it in a save header record with a zero vector and type 2; noun guessed"
}
```
