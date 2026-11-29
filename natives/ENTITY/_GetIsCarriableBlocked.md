---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_CARRIABLE_BLOCKED

```c
// 0x7F09F2655807E344
BOOL _GET_IS_CARRIABLE_BLOCKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0B120",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CARRIABLE_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, bool) -> component 0x21 (1450da490) flags +0x10: bit 22 set, or bit 23 when the bool is true; scripts call it with 0 and treat the entity as carriable only when false, next to GET_CARRIABLE_ENTITY_STATE != 6 and _GET_ENTITY_CARRYING_FLAG(8); sorts after _GET_IS_BIRD, before 0xDBA0"
}
```
