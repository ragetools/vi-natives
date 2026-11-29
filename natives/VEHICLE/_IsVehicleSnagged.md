---
ns: VEHICLE
aliases: ["IS_VEHICLE_SPRAYABLE"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_SNAGGED

```c
// 0x72A056E47F0055EC
BOOL _IS_VEHICLE_SNAGGED(Entity p0);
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
 "estimate": "VEHICLE::_IS_VEHICLE_SNAGGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 14389faa0: 140203f50(vehicle) and physics component 1450bb780: |pos A - pos B|^2 >= 1.0 (144e409c0, two positions of the body); scripts treat it as a failure state beside 0xF6EE and 0xE8C4; GTA V IS_VEHICLE_SPRAYABLE fits the bracket but not the code",
 "scripthook_vi_guess": "IS_VEHICLE_SPRAYABLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
