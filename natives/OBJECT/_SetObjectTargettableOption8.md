---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_TARGETTABLE_OPTION_8

```c
// 0x2B4E089BA69A7F64
void _SET_OBJECT_TARGETTABLE_OPTION_8(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17630",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_TARGETTABLE_OPTION_8",
 "estimate_confidence": "low",
 "estimate_evidence": "Same targeting component 0x3B, flag bit 0x400000 (the bit _SET_ENTITY_TARGETTABLE maps from mask 256); shared.story000 sets 1 on a tracked entity; exact option unknown"
}
```
