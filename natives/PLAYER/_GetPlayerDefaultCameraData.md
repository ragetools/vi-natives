---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_DEFAULT_CAMERA_DATA

```c
// 0x27CA06ED6F004954
BOOL _GET_PLAYER_DEFAULT_CAMERA_DATA(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500BB0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_DEFAULT_CAMERA_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&struct[4]) -> bool: FUN_144517320 reads object DAT_1498c14c8 (FUN_144e6be00) through FUN_1432237e0 into 4 qwords; gamemodes camera code (with GET_FINAL_RENDERED_CAM_FOV) stores the bool and struct; what the object is is not established"
}
```
