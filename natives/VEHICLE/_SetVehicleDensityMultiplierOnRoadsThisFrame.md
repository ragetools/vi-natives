---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DENSITY_MULTIPLIER_ON_ROADS_THIS_FRAME

```c
// 0x48E24B3273B0167D
void _SET_VEHICLE_DENSITY_MULTIPLIER_ON_ROADS_THIS_FRAME(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A92940",
 "calls": 67,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DENSITY_MULTIPLIER_ON_ROADS_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> 1431091c0 keeps the minimum of this frame's requests in global 14a4a7d18 (beside 14a4a7d1c written by the density code), read by the population loop 143110a40; always called with SET_RANDOM / SET_PARKED / SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME; family clear, qualifier guessed"
}
```
