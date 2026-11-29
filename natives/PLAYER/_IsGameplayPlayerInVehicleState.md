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
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515c90 is true when FUN_1452dd650(local player ped id) is 5 or 6 (FUN_1452dd630); scripts call it with GET_VEHICLE_PED_IS_USING and DOES_ENTITY_EXIST; what states 5/6 are is not shown",
 "scripthook_vi_guess": "IS_PLAYER_BEING_ARRESTED_C7F3",
 "scripthook_vi_confidence": "inferred-medium"
}
```
