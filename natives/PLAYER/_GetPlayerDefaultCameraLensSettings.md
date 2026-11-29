---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_DEFAULT_CAMERA_LENS_SETTINGS

```c
// 0xB012E921F1238E28
BOOL _GET_PLAYER_DEFAULT_CAMERA_LENS_SETTINGS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500C10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_DEFAULT_CAMERA_LENS_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&struct[5]) -> bool: FUN_1445172d0 copies DAT_1498c14c8 +0x3d0..+0x3f0 (5 qwords) when FUN_140799480 accepts it; gamemodes uses it as the fallback for a 5-cell settings struct whose default has f_24 = 20.0"
}
```
