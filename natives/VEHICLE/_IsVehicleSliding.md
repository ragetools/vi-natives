---
ns: VEHICLE
aliases: ["IS_VEHICLE_SPRAYABLE", "_IS_VEHICLE_SNAGGED"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_SLIDING

```c
// 0x72A056E47F0055EC
BOOL _IS_VEHICLE_SLIDING(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A840",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_SLIDING",
 "estimate_confidence": "low",
 "estimate_evidence": "Gate 140203f50 (as 0xE8C4) then physics component 1450bb780 vector from 144e409c0 (shared with _IS_VEHICLE_GOING_BACKWARDS) with squared length >= 1.0; scripts treat it as a failure state beside 0xF6EE/0xE8C4.",
 "scripthook_vi_guess": "IS_VEHICLE_SPRAYABLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
