---
ns: VEHICLE
aliases: ["SET_VEH_HAS_NORMAL_RADIO", "_SET_VEHICLE_HAS_SIREN_LIGHTS_RESET"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_HAS_NO_SIREN_AUDIO

```c
// 0xF407B85AD006F6F0
void _SET_VEHICLE_HAS_NO_SIREN_AUDIO(Vehicle p0);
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
 "estimate": "VEHICLE::_SET_VEHICLE_HAS_NO_SIREN_AUDIO",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle) lights/siren component byte +0x61 |= 2, a one-shot request; called after SET_VEHICLE_LIGHTS(3) and before light-state natives on scripted vehicles",
 "scripthook_vi_guess": "SET_VEH_HAS_NORMAL_RADIO",
 "scripthook_vi_confidence": "inferred-medium"
}
```
