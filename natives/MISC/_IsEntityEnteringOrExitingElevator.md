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
 "estimate_evidence": "confidence:low: 145daa4d0: entity types 2..4, elevator instance (141979c80) car +0x90 -> 145112f30 -> 1451131b0 tests the car's lists +0x2c/+0x30 and +0x3c/+0x40, while _IS_ENTITY_IN_ELEVATOR (0x692C, 1457edbe0) tests list +0x1c/+0x20; scripts wait until both peds are IN and neither is this, so it is a transition state; which transition is a guess"
}
```
