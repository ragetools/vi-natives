---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_AMBIENT_VEHICLE_AI_FLAG

```c
// 0xAA47986C76046EAA
void _SET_AMBIENT_VEHICLE_AI_FLAG(Vehicle p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04A8E0B0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bit) sets the bit in word +8 of the component (141755d40, shared with SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME) and in +0x3030 of the driver AI; twin of 0x9329 (word +4); scripts pass 2..5, 12 | blind second reading: _SET_ALLOWED_VEHICLE_AI_FLAG"
}
```
