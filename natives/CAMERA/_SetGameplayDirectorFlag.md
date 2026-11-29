---
ns: CAMERA
confidence: rage.tools estimate medium
---
## _SET_GAMEPLAY_DIRECTOR_FLAG

```c
// 0xE72CDC3C0B121FAC
void _SET_GAMEPLAY_DIRECTOR_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7500",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_GAMEPLAY_DIRECTOR_FLAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: (int flag, bool) -> void: 143cddac0 sets or clears (flag & 0x1f) in the bitmask +0xc18 of the gameplay camera director (145073c10); scripts pass (1, 0/1) around script cams; sorts after SET_GAMEPLAY_CAM_SHAKE_AMPLITUDE"
}
```
