---
ns: MISC
confidence: rage.tools estimate low
---
## _ENABLE_ALL_ELEVATOR_FLOORS

```c
// 0x4DF095208267EDC3
void _ENABLE_ALL_ELEVATOR_FLOORS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18DB0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ENABLE_ALL_ELEVATOR_FLOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c20b90: elevator instance (141979c80) +0x80/+0x88 bitset zeroed (145f40580 memset), the exact inverse of 0x9742's bit set; called in cleanups with the elevator id fields (f_298/f_300)"
}
```
