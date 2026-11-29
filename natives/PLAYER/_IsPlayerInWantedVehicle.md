---
ns: PLAYER
aliases: ["IS_PLAYER_ONLINE"]
confidence: rage.tools estimate low
---
## _IS_PLAYER_IN_WANTED_VEHICLE

```c
// 0xBD224F14ACBC17C1
BOOL _IS_PLAYER_IN_WANTED_VEHICLE();
```

## Return value

## Research
```json
{
 "rva": "0x04503260",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_IN_WANTED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: local player ped component (FUN_144dd7540) +0x898 entity, its per-vehicle-type component (FUN_14082c910: 0x224 types 7-8, 0x226 types 9-11, else 0x225) byte +0x2D4 == 2; scripts OR it with GET_PLAYER_WANTED_LEVEL > 0 and use it with IS_PED_IN_ANY_VEHICLE; the vehicle state is a guess; between IS_PLAYER_FREE_FOR_AMBIENT_TASK and 0xF8F7",
 "scripthook_vi_guess": "IS_PLAYER_ONLINE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
