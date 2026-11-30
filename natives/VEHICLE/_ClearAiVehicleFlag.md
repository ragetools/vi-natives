---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_AI_VEHICLE_FLAG

```c
// 0xBFF4BED033D87F63
void _CLEAR_AI_VEHICLE_FLAG(Vehicle p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04A7F860",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Clears bit N in the vehicle component bitset (+0x5f8 +8) and in the driver-AI extension +0x3030 (141155000); nieauthored calls it as the false branch of setter 0xAA47986C76046EAA, paired with 0xC94F. | blind second reading: _CLEAR_AI_VEHICLE_FLAG_EXTRA"
}
```
