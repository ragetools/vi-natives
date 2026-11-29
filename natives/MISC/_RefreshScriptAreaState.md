---
ns: MISC
confidence: rage.tools estimate low
---
## _REFRESH_SCRIPT_AREA_STATE

```c
// 0xE63049942B4F0B55
void _REFRESH_SCRIPT_AREA_STATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504940",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REFRESH_SCRIPT_AREA_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id, bool) -> void: FUN_144514810 resolves the area (FUN_144f1f810) and calls FUN_143b45320(DAT_149e256f0, area +0x14 id, bool); two calls in storyhubs; what the manager does is unknown; between 0xB448 and 0x11FC"
}
```
