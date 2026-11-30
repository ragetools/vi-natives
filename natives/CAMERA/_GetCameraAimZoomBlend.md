---
ns: CAMERA
aliases: ["GET_CITY_DENSITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_CAMERA_AIM_ZOOM_BLEND

```c
// 0x026AE368712401DA
float _GET_CAMERA_AIM_ZOOM_BLEND();
```

## Return value

## Research
```json
{
 "rva": "0x03CD0D10",
 "calls": 101,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Returns float +0x104 of the camera singleton IS_AIM_CAM_ACTIVE also resolves; scripts OR it (> 0) with IS_FIRST_PERSON_AIM_CAM_ACTIVE, so an aim blend, not GET_CITY_DENSITY. | third blind reading agrees: _GET_CAMERA_AIM_ZOOM_LEVEL",
 "scripthook_vi_guess": "GET_CITY_DENSITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
