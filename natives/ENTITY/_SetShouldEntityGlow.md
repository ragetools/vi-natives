---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SHOULD_ENTITY_GLOW

```c
// 0x444E2D56C3138C38
void _SET_SHOULD_ENTITY_GLOW(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C161A0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SHOULD_ENTITY_GLOW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c23d50 sets bit 1 of +0x205 of the component FUN_1450bb780; used on carriables and stolen vehicles (TASK_CARRIABLE, _SET_ENTITY_CARRYING_FLAG); must sort before _SET_STATE_FLAG_OF_COMPOUND; meaning of the bit unknown"
}
```
