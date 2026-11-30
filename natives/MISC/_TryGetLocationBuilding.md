---
ns: MISC
aliases: ["_TRY_GET_POI_BUILDING"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_BUILDING

```c
// 0x69BA2F8A74D8585D
BOOL _TRY_GET_LOCATION_BUILDING(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92AE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_BUILDING",
 "estimate_confidence": "low",
 "estimate_evidence": "64-bit-keyed hashed map 0x1498F81F0 (0x50-byte entries); copies the entry (+0x20..) into the out struct and returns found; one script call next to an entity it checked with DOES_ENTITY_EXIST, reading f_38."
}
```
