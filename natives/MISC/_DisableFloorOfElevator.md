---
ns: MISC
aliases: ["_DISABLE_ELEVATOR_FLOOR"]
confidence: rage.tools exe-ghidra-medium
---
## _DISABLE_FLOOR_OF_ELEVATOR

```c
// 0x9742203B2FF3D67C
void _DISABLE_FLOOR_OF_ELEVATOR(int elevator, int floor);
```

## Parameters
* **elevator**:
* **floor**:

## Research
```json
{
 "rva": "0x03C18CC0",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Elevator instance +0x80 bitset |= 1<<floor; 0x4DF0 clears the set; scripts disable floors 0..5 one by one next to _DISABLE_ALL_FLOORS/_ENABLE_FLOOR_OF_ELEVATOR.",
 "estimate": "MISC::_DISABLE_ELEVATOR_FLOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c20c30: elevator instance 141979c80(id) +0x80 bitset OR= 1<<arg (word arg>>5); 0x4DF0 clears the whole set; scripts pass the elevator id with 0..11 (floor-sized); what reads the set is not traced, so DISABLE is a guess"
}
```
