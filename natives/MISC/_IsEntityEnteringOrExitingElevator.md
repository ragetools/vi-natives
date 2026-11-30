---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_ENTITY_ENTERING_OR_EXITING_ELEVATOR

```c
// 0xCFC87BA6400A3F2D
BOOL _IS_ENTITY_ENTERING_OR_EXITING_ELEVATOR(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19E20",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_IS_ENTITY_ENTERING_OR_EXITING_ELEVATOR",
 "estimate_confidence": "low",
 "estimate_evidence": "145daa4d0: entity types 2..4, elevator car (+0x90) record, tests the entity handle against two lists (+0x2c/+0x30, +0x3c/+0x40) beside _IS_ENTITY_IN_ELEVATOR's path; scripts test it together with _IS_ENTITY_IN_ELEVATOR."
}
```
