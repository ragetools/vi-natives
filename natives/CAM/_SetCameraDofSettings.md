---
ns: CAM
confidence: rage.tools estimate low
---
## _SET_CAMERA_DOF_SETTINGS

```c
// 0x120682EEA28614CE
void _SET_CAMERA_DOF_SETTINGS(Any* p0);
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
 "estimate": "CAM::_SET_CAMERA_DOF_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> FUN_1445129c0 (Ghidra I/O error twice, unread); gamemodes photo-camera code passes &p0->f_158 after lerping f_20 in 0.01..0.5, then calls 0xE7F3E8D743D569FC(&f_A8,0); placeholder name that sorts"
}
```
