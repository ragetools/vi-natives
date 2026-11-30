---
ns: PLAYER
aliases: ["_IS_PLAYER_VIEWING_PED"]
confidence: rage.tools estimate low
---
## _IS_PLAYER_WITH_PED_INTERACTION_READY

```c
// 0x317FC19343F91A7B
BOOL _IS_PLAYER_WITH_PED_INTERACTION_READY(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503560",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_WITH_PED_INTERACTION_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "true if global flag DAT_14a9515a0 set; else compares local player and ped positions (<= 200 m, 40000 squared) plus interior/vehicle state checks on both; script requires it for a persistent character ped"
}
```
