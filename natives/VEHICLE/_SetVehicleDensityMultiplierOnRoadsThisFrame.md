---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_DENSITY_MULTIPLIER_ON_ROADS_THIS_FRAME

```c
// 0x48E24B3273B0167D
void _SET_VEHICLE_DENSITY_MULTIPLIER_ON_ROADS_THIS_FRAME(float multiplier);
```

## Parameters
* **multiplier**:

## Research
```json
{
 "rva": "0x04A92940",
 "calls": 67,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) keeps the minimum of this frame's requests in a global next to the density globals; always called beside SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME / RANDOM / PARKED with the same value | blind second reading: _SET_VEHICLE_DENSITY_MULTIPLIER_MOVING_THIS_FRAME"
}
```
