---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_COMPONENT_INDEX_BY_NAME

```c
// 0x5F92584040AFFA8B
int _GET_COMPONENT_INDEX_BY_NAME(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A82780",
 "calls": 176,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_COMPONENT_INDEX_BY_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) -> int: FUN_141244dc0 walks the list +0x304/+0x308 of vehicle component 0x1E (FUN_144e681d0) and returns entry+0x20 of the entry whose name hash matches (\"tracker\", \"cargo\"); result fed to 0xBAF45734; the noun is unknown"
}
```
