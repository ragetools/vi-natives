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
 "estimate_evidence": "local player ped component +0x898 vehicle, its per-vehicle-type component (0x224..0x226 by type byte +0xfa) byte +0x2D4 == 2; scripts OR it with GET_PLAYER_WANTED_LEVEL > 0 and speed checks; meaning of state 2 guessed",
 "scripthook_vi_guess": "IS_PLAYER_ONLINE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
