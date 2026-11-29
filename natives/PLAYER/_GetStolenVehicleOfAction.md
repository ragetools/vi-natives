---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_STOLEN_VEHICLE_OF_ACTION

```c
// 0xD17899AA468EB30F
Entity _GET_STOLEN_VEHICLE_OF_ACTION();
```

## Return value

## Research
```json
{
 "rva": "0x04501F40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_STOLEN_VEHICLE_OF_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> entity: FUN_144516310 takes the first present of three actions 0x047008ED/0xE7298C29/0x1A3D21D8 in the player action library DAT_14a9b3e18 (FUN_140494be0, FUN_140629100) and returns its +0x58 entity; the script checks IS_ENTITY_A_VEHICLE on it; \"stolen\" is a guess"
}
```
