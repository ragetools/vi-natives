---
ns: CAMERA
confidence: rage.tools exe-ghidra-medium
---
## _SET_GAMEPLAY_DIRECTOR_FLAG

```c
// 0xE72CDC3C0B121FAC
void _SET_GAMEPLAY_DIRECTOR_FLAG(int flag, BOOL toggle);
```

## Parameters
* **flag**:
* **toggle**:

## Research
```json
{
 "rva": "0x03CD7500",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "sets or clears (flag & 0x1f) in the bitmask +0xc18 of the gameplay camera director (0x145073c10); scripts pass (1,1) with SET_FAR_DRAW_VEHICLES when no script cam renders and (1,0) on cleanup.",
 "estimate": "CAMERA::_SET_GAMEPLAY_DIRECTOR_FLAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: (int flag, bool) -> void: 143cddac0 sets or clears (flag & 0x1f) in the bitmask +0xc18 of the gameplay camera director (145073c10); scripts pass (1, 0/1) around script cams; sorts after SET_GAMEPLAY_CAM_SHAKE_AMPLITUDE"
}
```
