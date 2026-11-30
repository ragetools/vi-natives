---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _RESET_ALL_VEHICLE_DIRT

```c
// 0x64F3F1110638A77E
void _RESET_ALL_VEHICLE_DIRT(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D7A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> vehicle component 144ec8c40 (the one SET_VEHICLE_DIRT_LEVEL writes through 140967b90 layer 0): 140967b90 layers 0 and 2 to 0, clears bytes +0x40.. (143d3b2e0..310) and zeroes the 14506fda0/fe30/fea0 layers (fea0 is 0x9B34CD75B2EA1B68's); shared.cs calls it beside SET_VEHICLE_DIRT_LEVEL(0), 0x9B34(0), 0x5575(0), _SET_VEHICLE_WET_LEVEL(0); must sort below 0x0E67/0xE099/0x627B in the sam"
}
```
