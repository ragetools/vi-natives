---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_AMBIENT_VEHICLE_BEHAVIOUR_FLAG

```c
// 0x9329D1192BF3BB2D
void _SET_AMBIENT_VEHICLE_BEHAVIOUR_FLAG(Vehicle p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04A8E110",
 "calls": 201,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bit) sets the bit in word +4 of the 141755d40 component and in driver-AI component 0x30011 (+0x302c); twin of 0xAA47 (word +8); scripts pass 1..5, 10 after drive tasks | blind second reading: _SET_ALLOWED_VEHICLE_BEHAVIOUR_FLAG"
}
```
