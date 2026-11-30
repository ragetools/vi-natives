---
ns: ENTITY
aliases: ["_GET_IS_CARRIABLE_BLOCKED"]
confidence: rage.tools estimate low
---
## _GET_IS_CARRIABLE_ENTITY_BLOCKED

```c
// 0x7F09F2655807E344
BOOL _GET_IS_CARRIABLE_ENTITY_BLOCKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0B120",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CARRIABLE_ENTITY_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity -> component (1450da490) flags +0x10: true if bit 22 set, or bit 23 when the bool is set. Scripts pass 0 beside GET_CARRIABLE_ENTITY_STATE/_GET_CARRIABLE_ENTITY_CARRY_TYPE and treat the entity as carriable only when it returns false."
}
```
