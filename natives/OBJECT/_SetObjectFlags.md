---
ns: OBJECT
aliases: ["_SET_OBJECT_INTERACTION_PRESET"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_FLAGS

```c
// 0x010C80883550D433
void _SET_OBJECT_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C171F0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (14133bbd0) + int -> 1415267d0(+0x9c, value, 0); callers pass 0, 40 and 24; last before SET_OBJECT_FORCE_VEHICLES_TO_AVOID; what the int sets is not identified"
}
```
