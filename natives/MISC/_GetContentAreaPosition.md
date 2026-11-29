---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CONTENT_AREA_POSITION

```c
// 0x8CC0BAF364B79654
Entity _GET_CONTENT_AREA_POSITION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1130",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_CONTENT_AREA_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> Vector3: FUN_144f1f810 area, extension type 0x37 via FUN_144f93d60, returns +0x50/+0x58; bracket 0xA0A8..0xAD99 (estimated GET_CONTENT_LOCATION_STATE) forces a GET_CO* prefix"
}
```
