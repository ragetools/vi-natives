---
ns: HUD
aliases: ["_TRY_GET_LOCATION_ZONE_FLAGS"]
confidence: rage.tools estimate low
---
## _UI_CONTEXT_GET_USE_FLAGS

```c
// 0x0272DACEE5EA99AD
BOOL _UI_CONTEXT_GET_USE_FLAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A2B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_UI_CONTEXT_GET_USE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d4e0: map 1 of DAT_149e24e78, copies flag bits of entry byte +0x19 into *out (map-1 twin of 0x4DE9); scripts test out & 16 / & 32 and use it as 0x4DE9's fallback."
}
```
