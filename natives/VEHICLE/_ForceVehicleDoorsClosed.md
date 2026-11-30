---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_VEHICLE_DOORS_CLOSED

```c
// 0x6C3A3CC588007F74
void _FORCE_VEHICLE_DOORS_CLOSED(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A81840",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Takes vehicle component 14515d910 and runs 143d6d900 on every entry of its list (+0x98, count +0x94), which drives each part's joint (shared with LATCH_OBJECT_JOINT); one heist call site before a scripted sequence. | third blind reading agrees: _FORCE_VEHICLE_DOORS_LATCHED"
}
```
