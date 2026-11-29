---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _CONSTRAIN_ENTITY_TO_ENTITY

```c
// 0xFE05D47DDFE3E5D4
int _CONSTRAIN_ENTITY_TO_ENTITY(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C06880",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PHYSICS::_CONSTRAIN_ENTITY_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity A, struct*) -> int handle: struct (size word +0x70 == 0x40) holds entity B +8, offsets +0x18/+0x28, bone indices +0x38/+0x3c (14300ce30), floats +0x40/+0x44; builds a type-4 record (defaults -1.0, 0.01) and submits it to DAT_14a95dee0+0x20ba0 (141236280); the handle is later freed by 0x35CE4BC91654C7BA (REMOVE_ALL_SHOCKING_EVENTS..REMOVE_DECAL); used before ATTACH_ENTITY_TO"
}
```
