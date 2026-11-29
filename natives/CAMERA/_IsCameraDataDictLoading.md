---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _IS_CAMERA_DATA_DICT_LOADING

```c
// 0xD6B5E3B63D7A02DE
BOOL _IS_CAMERA_DATA_DICT_LOADING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3CC0",
 "calls": 128,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "same dictionary table DAT_14ab5d090 as _IS_CAM_DATA_DICT_LOADED (FUN_140b17100 state==3) but returns state<2 (FUN_140b17130); every call site is if !LOADED && !this then _LOAD_CAMERA_DATA_DICT; sorts after IS_CAM_SHAKING (the LOADED sibling at 0x3CD3C60 must also sort there, so its _IS_CAM_DATA_DICT_LOADED name is out of order)"
}
```
