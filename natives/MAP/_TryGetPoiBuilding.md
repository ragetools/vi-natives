---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_BUILDING

```c
// 0x69BA2F8A74D8585D
BOOL _TRY_GET_POI_BUILDING(Any p0, Any* p1);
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
 "estimate": "MAP::_TRY_GET_POI_BUILDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit key, &out) -> bool: open-addressed map DAT_1498f81f0/f8 (0x50-byte entries keyed by 64 bits), 140e5ee80 copies entry+0x20 out; called with an entity checked by DOES_ENTITY_EXIST"
}
```
