---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ANY_ENTITY_DATA

```c
// 0x52E4BD2C3639D638
BOOL _TAG_GET_ANY_ENTITY_DATA(int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466490",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_ANY_ENTITY_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope, &out) -> 142a03c90 searches the ped +0x100, vehicle +0x118, prop +0x130, +0x1a8, weapon pickup +0x1c0 and +0x1f0 lists and copies a 48-byte record; returns found; any-type form of the _DATA getters"
}
```
