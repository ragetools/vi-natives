---
ns: MISC
confidence: rage.tools estimate low
---
## _DISABLE_ELEVATOR_FLOOR

```c
// 0x9742203B2FF3D67C
void _DISABLE_ELEVATOR_FLOOR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C18CC0",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_DISABLE_ELEVATOR_FLOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c20c30: elevator instance 141979c80(id) +0x80 bitset OR= 1<<arg (word arg>>5); 0x4DF0 clears the whole set; scripts pass the elevator id with 0..11 (floor-sized); what reads the set is not traced, so DISABLE is a guess"
}
```
