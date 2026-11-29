---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_SUB_ENTITY_OF_DOOR

```c
// 0xCE5A199ACE0F5739
Entity _GET_SUB_ENTITY_OF_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3440",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "OBJECT::_GET_SUB_ENTITY_OF_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: door id -> FUN_140686700 record, entity +0x2C (FUN_1454aa3e0), then a linked entity of it (FUN_1430a9c90 child list via vfunc +0x238, else FUN_1430a9bc0 handle +0x3d0) returned as a 2-cell entity; fed by _GET_DOOR_FROM_HASH, scripts then set threat tier and lock-on offset on the result; which part of the door it is is not read; name also clears _GET_SECONDS_SINCE_BASE_YEAR at"
}
```
