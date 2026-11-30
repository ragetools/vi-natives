---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE

```c
// 0x4C4D76F1366EEE3A
BOOL _GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF020",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1413be360: type < 10, local player component FUN_144da6540 +0x13FC[type] holds a script area id, area FUN_144f1f810 with extension 0x91, copies {id, hash, 0, +0x20} to out; club scripts call with type 4 and compare f_0 to hashes"
}
```
