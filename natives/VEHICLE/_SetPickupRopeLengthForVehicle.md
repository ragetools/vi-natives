---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_PICKUP_ROPE_LENGTH_FOR_VEHICLE

```c
// 0x6491AA8BD4A69DB8
void _SET_PICKUP_ROPE_LENGTH_FOR_VEHICLE(Vehicle p0, float p1, float p2, BOOL p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A90E60",
 "calls": 32,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(vehicle, float, float, bool, index) -> 14388d960 on comp 0x2d +0xd8 rope array (+0x1c4 count, +0x1c8 entries of 0x290): entry +0x14c = first float, +0x150/+0x154 = second, +0x130 bit6 = bool, index -1 = all; SET_PICKUP_ROPE_LENGTH_FOR_CARGOBOB (0x4a90df0) calls the same core with index -1 after a vehicle-type 5..6 check, and this generic one sorts right after it"
}
```
