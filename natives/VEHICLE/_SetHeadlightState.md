---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HEADLIGHT_STATE

```c
// 0x4F5D183C846CFE99
void _SET_HEADLIGHT_STATE(Vehicle p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8FB40",
 "calls": 37,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HEADLIGHT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, state<4, mode<=2 else 0, time) -> lights component (144e9dbe0) 144ec4230(comp, 4, state, mode, time) writes +0x60 bits 0..2 and drives the light clip; scripts call it beside SET_VEHICLE_LIGHTS / SET_VEHICLE_FULLBEAM"
}
```
