---
ns: CAM
confidence: rage.tools estimate low
---
## _SET_PHOTO_MODE_FILTER_SETTINGS

```c
// 0xE7F3E8D743D569FC
void _SET_PHOTO_MODE_FILTER_SETTINGS(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045070E0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAM::_SET_PHOTO_MODE_FILTER_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*,int) -> FUN_144511a20 copies a 32-byte struct to FUN_143224290(DAT_1498c14c8, &s, int); gamemodes photo camera calls it with &p0->f_A8 right after 0x120682EEA28614CE; placeholder name that sorts before SET_PLAYER_ACTION_*"
}
```
