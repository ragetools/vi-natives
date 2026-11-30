---
ns: ENTITY
aliases: ["_SET_PROP_CARRY_OFFSET"]
confidence: rage.tools estimate low
---
## _SET_PORTABLE_ENTITY_CARRY_OFFSET

```c
// 0x4A6560C618A11572
void _SET_PORTABLE_ENTITY_CARRY_OFFSET(Entity p0, Vector3 p1, BOOL p2, float p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C15BF0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PORTABLE_ENTITY_CARRY_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "reaches a function shared with _SET_ENTITY_CARRYING_FLAG; called once right before 2A60/CA83/0AFE on the same carried prop with (vector global, 0, -1.0, 1); a carry placement, body only partly read"
}
```
