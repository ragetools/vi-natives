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
 "estimate_evidence": "Same event-component path as _REGISTER_ENTITY_EVENT_HANDLER but list 1, event hash defaults to 0x733a7 when 0; returns a 2-cell handle; scripts call it right after _REGISTER_ENTITY_EVENT_HANDLER with (ped, delegate, 0/hash)."
}
```
