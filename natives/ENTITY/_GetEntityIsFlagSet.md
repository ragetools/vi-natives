---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_IS_FLAG_SET

```c
// 0xBA0B3E22173F9FD0
BOOL _GET_ENTITY_IS_FLAG_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0A120",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ENTITY_IS_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, index<4) -> 142084dc0: component 144fa4e80, 14003d990(+0x10, +0x108) -> bit index of the result. Index 0 in every call; same component as 06E0"
}
```
