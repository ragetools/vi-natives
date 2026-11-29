---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_DENSITY_MULTIPLIER_CAP

```c
// 0x5500241FDEFFE663
void _SET_VEHICLE_DENSITY_MULTIPLIER_CAP(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A928F0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> 144a9e3a0: 143109200 stores global 14a4a7d1c (cap of the random-vehicle product 14513f300 = min(d14*...,d1c)) and 143109210 stores 14a4a7d24 (cap of the parked product, the one 0xE065 sets); mirrors SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME, whose helper 144a9e360 writes the per-frame d14 and d20; scripts pass 0 / 0.3 with 0xE065; sorts before 0x48E2 and SET_VEHICLE_DENSITY_MULTIPLIER_T"
}
```
