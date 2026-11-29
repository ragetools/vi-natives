---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_EVENT_HANDLER_DEFERRED

```c
// 0x47AD80BB81FD40B6
Entity _REGISTER_ENTITY_EVENT_HANDLER_DEFERRED(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C10210",
 "calls": 720,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "ENTITY::_REGISTER_ENTITY_EVENT_HANDLER_DEFERRED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1437d3ef0 list 2; the trios now order: register 47AD (list 2) < 51AB (list 0, shipped _REGISTER_ENTITY_EVENT_HANDLER) < F73E (list 1, after 22AC) and unregister E742 (list 2) < 82DF (list 0) < BB70 (list 1), so list 2's name is list 0's plus a suffix; list 1 defaults the event to 0x733A7; the suffix is unsettled"
}
```
