---
ns: ENTITY
aliases: ["_GET_ENTITY_IS_FLAG_SET"]
confidence: rage.tools estimate low
---
## _GET_ENTITY_INTERACTION_ACTIVE

```c
// 0xBA0B3E22173F9FD0
BOOL _GET_ENTITY_INTERACTION_ACTIVE(Entity p0, int p1);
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
 "estimate": "ENTITY::_GET_ENTITY_INTERACTION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "142084dc0: index<4, item component 144fa4e80, ORs +0x10 and +0x108 via the helper _GET_ENTITY_INTERACTION_ENABLED also uses and tests bit index. Scripts poll it with index 0 before advancing an interaction."
}
```
