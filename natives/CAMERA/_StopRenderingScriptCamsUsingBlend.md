---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _STOP_RENDERING_SCRIPT_CAMS_USING_BLEND

```c
// 0xEE35B42DB169C5D0
void _STOP_RENDERING_SCRIPT_CAMS_USING_BLEND(BOOL p0, float p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03CD93D0",
 "calls": 14,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(bool render, float, int, int, int): FUN_143cdc0a0 calls the same core FUN_143cdbfd0 as STOP_RENDERING_SCRIPT_CAMS_USING_CATCH_UP (FUN_143cdbfb0, next handler) with the two extra ints and a flag (a or b nonzero); scripts pass (0,0,31,0,0), (0,3.0,5,2,1); sorts before ..._USING_CATCH_UP and after STOP_GAMEPLAY_CAM_SHAKING"
}
```
