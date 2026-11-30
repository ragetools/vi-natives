---
ns: PLAYER
aliases: ["IS_PLAYER_BEING_ARRESTED_C7F3"]
confidence: rage.tools estimate low
---
## _IS_GAMEPLAY_PLAYER_IN_VEHICLE_STATE

```c
// 0xC7F3EAEFAB7558ED
BOOL _IS_GAMEPLAY_PLAYER_IN_VEHICLE_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04502C20",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_GAMEPLAY_PLAYER_IN_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "local player ped property 0xDD068F98 (same reader as 0x379D) equals 5 or 6; introprologue calls it only after GET_VEHICLE_PED_IS_USING returned an existing vehicle; states 5/6 not identified",
 "scripthook_vi_guess": "IS_PLAYER_BEING_ARRESTED_C7F3",
 "scripthook_vi_confidence": "inferred-medium"
}
```
