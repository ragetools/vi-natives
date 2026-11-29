---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_ENTITY_EVENT_HANDLER

```c
// 0xF73E2ACAF9E7A743
Entity _REGISTER_SCRIPT_ENTITY_EVENT_HANDLER(Entity p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C10760",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "ENTITY::_REGISTER_SCRIPT_ENTITY_EVENT_HANDLER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, System.Delegate, int) -> handle: 1437d3ef0(comp 144e688c0, out, delegate, id, 1) = entity event callback list 1 (list 0 is _REGISTER_ENTITY_EVENT_HANDLER, list 2 is 0x47AD; unregister twin 0xBB70 at 3c17c70 after _UNREGISTER_ENTITY_EVENT_HANDLER); objects get 1412160d0 first; must sort after _REGISTER_GOAL_CONTEXT_CALLBACKS, the qualifier is invented"
}
```
