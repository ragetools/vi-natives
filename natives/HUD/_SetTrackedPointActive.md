---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_TRACKED_POINT_ACTIVE

```c
// 0xB4FE99E6417FB9C0
BOOL _SET_TRACKED_POINT_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C3F90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_SET_TRACKED_POINT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, bool) -> bool; called with an id just made by 0x62918CED; handler not followed; earlier estimate kept"
}
```
