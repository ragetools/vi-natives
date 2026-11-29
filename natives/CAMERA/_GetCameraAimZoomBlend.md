---
ns: CAMERA
aliases: ["GET_CITY_DENSITY"]
confidence: rage.tools estimate low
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
 "estimate": "CAMERA::_GET_CAMERA_AIM_ZOOM_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept, nothing new: float +0x104 of the singleton found by type key 0x0137C781 (0x144eb0870, unresolved); only GET_CITY_DENSITY among list names in GET_CAM_ROT..GET_CLOCK_DAY_OF_MONTH returns a float with no args and it does not fit the aim-cam use",
 "scripthook_vi_guess": "GET_CITY_DENSITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
