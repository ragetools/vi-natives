---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_ARREST_WARNING_ENABLED

```c
// 0xF3A4CABAD7CC3D19
void _SET_ARREST_WARNING_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8530",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_ARREST_WARNING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "byte DAT_14ab73228+0x3130 = arg; shared.cs sets it from whether a UI context handle is active in the same law UI code"
}
```
