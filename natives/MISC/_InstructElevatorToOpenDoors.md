---
ns: MISC
confidence: rage.tools estimate low
---
## _INSTRUCT_ELEVATOR_TO_OPEN_DOORS

```c
// 0xC2C63EA7453EAD41
void _INSTRUCT_ELEVATOR_TO_OPEN_DOORS(int p0, int p1, BOOL p2, float p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C19DB0",
 "calls": 430,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_OPEN_DOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: request type 0 (also creates the floor record); new: scripts pass 0x3E6850828449100F (current floor) as its floor argument, which fixes the parameter, not the verb; OPEN still rests on OpenElevatorActionData and the wait on the door ratio"
}
```
