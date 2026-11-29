---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RELEASE_TRACKED_ENTITY

```c
// 0xE7140EE413B80B9F
void _RELEASE_TRACKED_ENTITY(Any* p0, BOOL p1);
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
 "estimate": "ENTITY::_RELEASE_TRACKED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&entity, bool) -> 1416753d0(entity, !bool); callers pass (&local, 0) in planesmuggling/worldevents next to _DELETE_CARRIABLE; effect unread; between 1F33 and 4D28"
}
```
