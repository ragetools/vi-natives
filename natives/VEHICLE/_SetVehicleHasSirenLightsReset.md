---
ns: VEHICLE
aliases: ["SET_VEH_HAS_NORMAL_RADIO"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_HAS_SIREN_LIGHTS_RESET

```c
// 0xF407B85AD006F6F0
void _SET_VEHICLE_HAS_SIREN_LIGHTS_RESET(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A93660",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_HAS_SIREN_LIGHTS_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> component 0x1c +0x61 |= 2 (one-shot request); called between SET_VEHICLE_LIGHTS(3) and 0x4F5D183C846CFE99(veh,0,0,0); bracket SET_VEHICLE_HAS_MUTED_SIRENS..SET_VEHICLE_HAS_STRONG_AXLES; meaning guessed",
 "scripthook_vi_guess": "SET_VEH_HAS_NORMAL_RADIO",
 "scripthook_vi_confidence": "inferred-medium"
}
```
