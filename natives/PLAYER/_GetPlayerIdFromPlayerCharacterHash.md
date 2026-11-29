---
ns: PLAYER
confidence: rage.tools exe-behaviour
---
## _GET_PLAYER_ID_FROM_PLAYER_CHARACTER_HASH

```c
// 0x0CDE8ACB5D22736D
int _GET_PLAYER_ID_FROM_PLAYER_CHARACTER_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045011F0",
 "calls": 94,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "character hash -> FUN_140c18350 finds the player record (DAT_14a94b7a8+0x150, stride 0x170) whose character +0x14 matches and returns its id +0xC, else 0; called as 0x35AC71F2B30D834B(this(_GET_PARTNER_PLAYER_CHARACTER_HASH())) to get a ped; sorts GET_PLAYER_ID_FROM_PED..GET_PLAYER_INDEX, vocabulary of _GET_PLAYER_CHARACTER_HASH / _GET_PLAYER_ID_FROM_PED"
}
```
