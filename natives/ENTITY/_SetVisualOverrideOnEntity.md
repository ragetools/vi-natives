---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_VISUAL_OVERRIDE_ON_ENTITY

```c
// 0x86F7B27E53A30C34
void _SET_VISUAL_OVERRIDE_ON_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16C50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_VISUAL_OVERRIDE_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL) -> 142616860: under lock 0x147663cc0 (the entity-slot system of B385/8355/8322/AE2E) finds or adds the entity's record (14260cc00) and stores BOOL at +0x14; a shared script sets 1 right after building a 1024x1024 render target object and 0 on cleanup; meaning unknown"
}
```
