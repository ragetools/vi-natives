---
ns: CAMERA
confidence: rage.tools estimate low
---
## _CREATE_CAMERA_DATA_REQUEST

```c
// 0x15235934F23A5F99
Any _CREATE_CAMERA_DATA_REQUEST();
```

## Return value

## Research
```json
{
 "rva": "0x03212B70",
 "calls": 449,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CAMERA::_CREATE_CAMERA_DATA_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "Zero-arg factory of script class 0xAAA7E6EBA356DC53. 449 sites: after _LOAD_CAMERA_DATA_DICT/_IS_CAM_DATA_DICT_LOADED they store it, call .Load(&{dict,name}) and poll .IsLoaded(); a camera data load request."
}
```
