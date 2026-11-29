---
ns: PLAYER
aliases: ["VI_GET_PLAYER_CHARACTER_HASH"]
confidence: rage.tools exe-behaviour
---
## _GET_PLAYER_CHARACTER_HASH

```c
// 0x6BB683FC651CCE47
int _GET_PLAYER_CHARACTER_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500A90",
 "calls": 2789,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(player) -> hash: FUN_1420f4d80 resolves the player (FUN_1404b0330 +0x9c -> FUN_141029fa0) and returns **(+0x50); scripts call it on GET_PLAYER_INDEX() and compare with 0x072B3FF4 = joaat(\"player_jason\") and 0xD058819F = joaat(\"player_lucia\"); first after GET_PED_MODEL_NAME_IN_POPULATION_SET, below the dozen unnamed before GET_PLAYER_GROUP",
 "scripthook_vi_guess": "VI_GET_PLAYER_CHARACTER_HASH",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
