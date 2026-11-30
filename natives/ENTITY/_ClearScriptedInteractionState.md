---
ns: ENTITY
aliases: ["_CLEAR_INTERACTION_ENTITY_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_SCRIPTED_INTERACTION_STATE

```c
// 0x8AFBFE47C719B4D7
void _CLEAR_SCRIPTED_INTERACTION_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C065F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_SCRIPTED_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "entity -> interaction component (140a0aa60) -> lazily allocated sub-record +0x1e0, writes qword +0xa90 = 2; called on an interactive object accessor (f_28.Method_15) when a flag bit 2048 is set"
}
```
