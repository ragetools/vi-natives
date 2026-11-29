---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_ENTITY_IN_SCRIPT_LIST

```c
// 0x2406FA358778EF86
BOOL _HAS_ENTITY_IN_SCRIPT_LIST(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88000",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_ENTITY_IN_SCRIPT_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 14386b970 walks a global entity list (140897ee0) for the vehicle; callers gate speech on a tagged vehicle with it; purpose unknown"
}
```
