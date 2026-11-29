---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_CARGO_FROM_VEHICLE

```c
// 0x573F8825B35ADF1C
void _CLEAR_CARGO_FROM_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F960",
 "calls": 69,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_CARGO_FROM_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool): on component 1414a1cd0 sets flag 0x800 at +0x14 when true (clears it when false); when true also resets component 1454bc500 (14015dfe0) and removes the \"cargo\" (0xF225A922) entry of the vehicle inventory component 0x1E (143d1ed80/143d1e200); called on parked mission vehicles with handbrake and doors locked"
}
```
