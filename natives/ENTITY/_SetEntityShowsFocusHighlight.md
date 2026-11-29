---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_SHOWS_FOCUS_HIGHLIGHT

```c
// 0x3301ED661ADF9363
void _SET_ENTITY_SHOWS_FOCUS_HIGHLIGHT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14DD0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_SHOWS_FOCUS_HIGHLIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): same component 0x3B as 6769, FUN_1412b3d80(comp, 0x20, BOOL) = flag 32; always called with 6769 after the interactive-focus registration; bracket SET_ENTITY_SHOULD_FREEZE_WAITING_ON_COLLISION.._SET_ENTITY_TARGETTABLE; noun a guess"
}
```
