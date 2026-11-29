---
ns: PLAYER
aliases: ["VI_GET_SECONDARY_PLAYER_PED"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_PARTNER_PED

```c
// 0xDA47D31E9BE29968
Entity _GET_PARTNER_PED();
```

## Return value

## Research
```json
{
 "rva": "0x04500980",
 "calls": 3129,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "() -> Ped: FUN_1420f4db0 takes the partner character hash at player manager DAT_14a94b7a8+0x138, looks it up in DAT_14a9ec8e8 (FUN_145168730) and writes the entity at +0x38; scripts guard every use with 0x11826210 and treat it as the second protagonist (REGISTER_TARGET both ways with an enemy, distance to PLAYER_PED_ID, CLEAR_PED_TASKS + SET_PED_AS_NO_LONGER_NEEDED); sorts before 0xD619914E so PED",
 "scripthook_vi_guess": "VI_GET_SECONDARY_PLAYER_PED",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
