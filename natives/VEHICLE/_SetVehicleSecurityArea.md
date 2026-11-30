---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SECURITY_AREA

```c
// 0xFA91C563F03ADBB8
void _SET_VEHICLE_SECURITY_AREA(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94550",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SECURITY_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "(Vector3, int) pushes a 0x7b0-byte record (coords, flag, matrices) into a fixed-size global queue; scripts pass a vehicle's or a location's coords with 0/1; purpose unclear"
}
```
