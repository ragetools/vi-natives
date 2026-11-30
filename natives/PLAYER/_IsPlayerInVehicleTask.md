---
ns: PLAYER
aliases: ["IS_PLAYER_IN_CUTSCENE"]
confidence: rage.tools estimate low
---
## _IS_PLAYER_IN_VEHICLE_TASK

```c
// 0x07A98578D6B1A671
BOOL _IS_PLAYER_IN_VEHICLE_TASK(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503200",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_IN_VEHICLE_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "player ped -> task tree +0x650: task type 0x10 passing FUN_1402eaf70, or task type 0x9c whose vfunc +0x488 is true; scripts call it right after warping the player into or out of a vehicle; task identities guessed"
}
```
