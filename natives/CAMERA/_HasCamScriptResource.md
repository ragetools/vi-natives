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
 "estimate_evidence": "confidence:low: (cam) -> bool: 141f67db0(&DAT_14aad5eb0, 0x12, cam, 0) != 0, a script-resource lookup of type 0x12; one site: SET_CAM_ACTIVE(cam,false); if !this { RENDER_SCRIPT_CAMS(false); DESTROY_CAM }; HAS_ keeps it after _GET_YEAR_FROM_SECONDS"
}
```
