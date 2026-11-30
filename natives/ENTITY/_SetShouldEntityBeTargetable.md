---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SHOULD_ENTITY_BE_TARGETABLE

```c
// 0x4B19141A09177B76
void _SET_SHOULD_ENTITY_BE_TARGETABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16120",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SHOULD_ENTITY_BE_TARGETABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "targetting component 0x3b (1412b3d10, shared with _SET_ENTITY_TARGETTABLE; created if missing) bit 0 of +0x10 set/cleared, then its change callback"
}
```
