---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_EVENT_HANDLER_DEFERRED

```c
// 0x47AD80BB81FD40B6
Entity _REGISTER_ENTITY_EVENT_HANDLER_DEFERRED(Entity p0, int p1, Any p2);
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
 "estimate_evidence": "Resolves entity, gets event component, 1437d3ef0(comp, out, delegate, eventHash, list 2) returns a 2-cell handle; scripts pass (ped, hash, delegate) and pair it with unregister 0xE742; sibling of _REGISTER_ENTITY_EVENT_HANDLER (list 0)."
}
```
