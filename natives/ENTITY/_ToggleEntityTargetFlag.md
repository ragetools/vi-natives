---
ns: ENTITY
confidence: rage.tools estimate low
---
## _TOGGLE_ENTITY_TARGET_FLAG

```c
// 0x7147E84E70E04AF7
void _TOGGLE_ENTITY_TARGET_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C17840",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_TOGGLE_ENTITY_TARGET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL) -> 143c22370: entity component 0x3b (as 4B19, created when BOOL and missing) bit1 of +0x14 set/cleared, then its change callback with 0x21; one script sets it on a tagged entity (0x99F2649F4A35382E) at start and clears it at the end; must sort after SUPPRESS_SHOCKING_EVENTS_NEXT_FRAME and before the non-looped particle triggers"
}
```
