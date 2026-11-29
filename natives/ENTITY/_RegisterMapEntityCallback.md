---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REGISTER_MAP_ENTITY_CALLBACK

```c
// 0xF6EC0E721D91F1EA
BOOL _REGISTER_MAP_ENTITY_CALLBACK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C10580",
 "calls": 118,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_REGISTER_MAP_ENTITY_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: component 0x16 stores one delegate (+0x94) with the thread (+0x98); used with IS_MAP_ENTITY_PINNED; event meaning unknown"
}
```
