---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_PARKED_VEHICLE_DENSITY_MULTIPLIER_CAP

```c
// 0xE0650B81A99AC517
void _SET_PARKED_VEHICLE_DENSITY_MULTIPLIER_CAP(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A90870",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> 143109210 stores global 14a4a7d24, read only by 144f566a0 = min(d20*d30*d10, d24)*d3c; d20 is the per-frame value SET_PARKED_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME writes (its helper 144aa0e80 -> 14095c760, reset to 1 each frame by 14095c700), so this is a persistent cap on the parked multiplier; scripts pass 0 / 0.3 with 0x5500241FDEFFE663 and SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_F"
}
```
