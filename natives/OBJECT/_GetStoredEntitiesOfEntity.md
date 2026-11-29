---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_STORED_ENTITIES_OF_ENTITY

```c
// 0x4CE7928F8528FBC5
Any _GET_STORED_ENTITIES_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13CC0",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_STORED_ENTITIES_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: dynamic entity (1407ba630, 0x291dd2f1) -> component 140d23460, list at +0xc0 -> new script array of the entity at each item +0xf8; gated at call sites by 0x99AA (has the component) and 0xFEF0; callers take element 0 or search it by model; between GET_PICKUP_OBJECT and GET_TIME_DIFFERENCE; the noun is a guess"
}
```
