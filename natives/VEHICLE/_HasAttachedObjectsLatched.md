---
ns: VEHICLE
aliases: ["_HAS_ENTITY_IN_SCRIPT_LIST"]
confidence: rage.tools estimate low
---
## _HAS_ATTACHED_OBJECTS_LATCHED

```c
// 0x2406FA358778EF86
BOOL _HAS_ATTACHED_OBJECTS_LATCHED(Vehicle p0);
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
 "estimate": "VEHICLE::_HAS_ATTACHED_OBJECTS_LATCHED",
 "estimate_confidence": "low",
 "estimate_evidence": "140897ee0 per-vehicle list of entity handles, checks entries of type 4 and their component +0x308; callers gate speech/prop checks on a tagged vehicle; purpose unknown"
}
```
