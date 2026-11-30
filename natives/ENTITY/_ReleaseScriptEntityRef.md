---
ns: ENTITY
aliases: ["_RELEASE_TRACKED_ENTITY"]
confidence: rage.tools estimate low
---
## _RELEASE_SCRIPT_ENTITY_REF

```c
// 0xE7140EE413B80B9F
void _RELEASE_SCRIPT_ENTITY_REF(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C10880",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_RELEASE_SCRIPT_ENTITY_REF",
 "estimate_confidence": "low",
 "estimate_evidence": "(&entity, bool): creates/flags carriable component 0x22 (helper shared with DETACH_CARRIABLE_ENTITY, _SET_ENTITY_CARRYING_FLAG) and hands the entity back to the world; scripts call (&obj, 0) after SET_OBJECT_AS_NO_LONGER_NEEDED."
}
```
