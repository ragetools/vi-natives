---
ns: MISC
aliases: ["_ENABLE_ALL_ELEVATOR_FLOORS"]
confidence: rage.tools exe-ghidra-medium
---
## _ENABLE_ALL_FLOORS_OF_ELEVATOR

```c
// 0x4DF095208267EDC3
void _ENABLE_ALL_FLOORS_OF_ELEVATOR(int elevator);
```

## Parameters
* **elevator**:

## Research
```json
{
 "rva": "0x03C18DB0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Elevator instance +0x80 floor bitset memset to zero, the inverse of 0x9742's per-floor bit set; called in cleanups after _CLEAR_ELEVATOR_QUEUE.",
 "estimate": "MISC::_ENABLE_ALL_ELEVATOR_FLOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c20b90: elevator instance (141979c80) +0x80/+0x88 bitset zeroed (145f40580 memset), the exact inverse of 0x9742's bit set; called in cleanups with the elevator id fields (f_298/f_300)"
}
```
