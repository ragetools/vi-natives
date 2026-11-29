---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_POI_ENTITY

```c
// 0x96C24F740576EE02
BOOL _CLEAR_HANDOFF_POI_ENTITY(int p0, Entity p1, BOOL p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0445CD60",
 "calls": 7,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_CLEAR_HANDOFF_POI_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, entity, bool, i64) -> bool: resolves the entity (140350170) and calls 142b23220 in the POI manager; callers read decorators first; a placeholder name that keeps the order"
}
```
