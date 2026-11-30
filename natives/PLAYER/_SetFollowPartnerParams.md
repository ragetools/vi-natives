---
ns: PLAYER
aliases: ["_SET_CAMERA_DOF_SETTINGS"]
confidence: rage.tools estimate low
---
## _SET_FOLLOW_PARTNER_PARAMS

```c
// 0x120682EEA28614CE
void _SET_FOLLOW_PARTNER_PARAMS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506210",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_FOLLOW_PARTNER_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "(struct*): passes the struct's vector (+0x10) and value (+0x20) to a camera system object (0x149e24e70+0x1B8) and refreshes it; gamemodes photo-camera code eases f_20 in 0.01..0.5 before calling it"
}
```
