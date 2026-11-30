---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_RECT_LIGHT_VERTICAL_ANGLE

```c
// 0x4A845CCF34305926
float _GET_RECT_LIGHT_VERTICAL_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501750",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_RECT_LIGHT_VERTICAL_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "light record float +0x70 times deg-to-rad, the companion of 0xEF7E (+0x68); shown with it for light type 3"
}
```
