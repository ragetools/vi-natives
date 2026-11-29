---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_AWAITING_DEEPLINK

```c
// 0x808588301E24E772
void _SET_AWAITING_DEEPLINK(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD63F0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_AWAITING_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: writes byte DAT_147bb4f18 +0x10, the flag 0x3D57 reads; scripts only call it with 0; sorts before SET_CAM_ACTIVE_WITH_INTERP"
}
```
