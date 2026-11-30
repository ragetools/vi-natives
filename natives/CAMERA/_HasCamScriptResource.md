---
ns: CAMERA
confidence: rage.tools estimate low
---
## _HAS_CAM_SCRIPT_RESOURCE

```c
// 0x5D51AD41BD033BA8
BOOL _HAS_CAM_SCRIPT_RESOURCE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD36C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "CAMERA::_HAS_CAM_SCRIPT_RESOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Searches every script handler of the resource manager DAT_14aad5eb0 for a resource of type 0x12 with this id; the one site, after SET_CAM_ACTIVE(cam,false), only RENDER_SCRIPT_CAMS(false)/DESTROY_CAM when this is false."
}
```
