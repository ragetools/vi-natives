---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEVATOR_FLOOR_REQUEST

```c
// 0xCAD100DE1C1D6C98
void _SET_ELEVATOR_FLOOR_REQUEST(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C1A610",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEVATOR_FLOOR_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1cce0: elevator instance +0xa4 = int, +0xa8 = bool; calls (e,3,1), (e,0,1), (e,-1,0); meaning of the int not traced"
}
```
