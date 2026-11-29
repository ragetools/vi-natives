---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PRIORITY_FOR_ENTITY

```c
// 0x38C4A028FEB899A0
void _SET_INTERACTION_PRIORITY_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C154B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_INTERACTION_PRIORITY_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c24ed0 clamps to -127..127 and writes byte +0xb40 of component 0x22 (FUN_1440cbf70, queued add when missing), the component of the INTERACTION setters; saharadelivery gives three props 100, 10, 1 after _SET_ENTITY_INTERACTION_VARIANT_ENABLED; a signed byte read as a priority is a guess"
}
```
