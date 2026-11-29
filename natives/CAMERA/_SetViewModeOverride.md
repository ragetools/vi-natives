---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_VIEW_MODE_OVERRIDE

```c
// 0xF800DCFF50A3EC2B
void _SET_VIEW_MODE_OVERRIDE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD8C10",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_VIEW_MODE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): thunk 0x143ddc190 -> 0x1441f8d20(bool*2) -> 0x145711080 stores 0 or 2 at +0x98 (old value to +0x9c) of the 0x2b95ea5e system (0x14510c780); scripts pass 0 when IS_FIRST_PERSON_CAMERA_ACTIVE and next to STOP_CODE_GAMEPLAY_HINT and gameplay heading limits; what mode 2 is was not traced"
}
```
