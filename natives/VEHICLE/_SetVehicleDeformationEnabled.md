---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DEFORMATION_ENABLED

```c
// 0xDD0FC4180A6C4582
void _SET_VEHICLE_DEFORMATION_ENABLED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92830",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DEFORMATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Damage component 0x1: true sets +0x584 bit1 and resets deformation state, false refreshes entity; scripts pair it with 0x9005 deformation scale and pass !toggle where 0x0EF0 gets toggle"
}
```
