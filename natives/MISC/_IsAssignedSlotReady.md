---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_ASSIGNED_SLOT_READY

```c
// 0xBC8E9CF06B508AA4
BOOL _IS_ASSIGNED_SLOT_READY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC4B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_ASSIGNED_SLOT_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slotId) -> bool: 1444d15f0 manager 140c1a840, record 14092eba0(id), (+0x114 & 3) == 3; the id comes from 0x8292BC7DDD7DFB5C (estimate _GET_ASSIGNED_LOCATION_SLOT_ID); one site"
}
```
