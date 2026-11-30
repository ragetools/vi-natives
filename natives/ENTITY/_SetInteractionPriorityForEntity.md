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
 "estimate_evidence": "Clamps to -127..127 and writes byte +0xb40 of component 0x22 (queued add when missing), the component of the INTERACTION setters; saharadelivery callers."
}
```
