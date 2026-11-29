---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_INTERACTION_ENTITY_STATE

```c
// 0x8AFBFE47C719B4D7
void _CLEAR_INTERACTION_ENTITY_STATE(Entity p0);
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
 "estimate": "ENTITY::_CLEAR_INTERACTION_ENTITY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 1458e95e0: component 140a0aa60 (the interaction component of 7151..1943) qword +0xa90 = 2; called on the interactive object (type_0F367E61B700FE22.Method_15, the accessor the INTERACTION setters use) after bone-position reads; what 2 means is unread; must sort after A69A and before 107B"
}
```
