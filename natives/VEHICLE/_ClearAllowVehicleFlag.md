---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ALLOW_VEHICLE_FLAG

```c
// 0xC94FBBCAD4B9A1F2
void _CLEAR_ALLOW_VEHICLE_FLAG(Vehicle p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04A7F8C0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Clears bit N of word +4 of the vehicle component (+0x5f8) and mirrors it at +0x302c/+0xe88 of the AI extension, updating the any-set byte +0x3078; clear twin of setter 0x9329D1192BF3BB2D in scripts. | blind second reading: _CLEAR_AI_VEHICLE_FLAG"
}
```
