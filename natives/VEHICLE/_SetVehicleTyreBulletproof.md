---
ns: VEHICLE
aliases: ["_SET_VEHICLE_TYRE_BREAKABLE"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_TYRE_BULLETPROOF

```c
// 0x066BB7701A1F08A3
void _SET_VEHICLE_TYRE_BULLETPROOF(Vehicle p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A94C10",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_TYRE_BULLETPROOF",
 "estimate_confidence": "low",
 "estimate_evidence": "Wheels component, wheel looked up by index table as SET_VEHICLE_TYRE_BURST/FIXED do, byte +0xbdc = bool; scripts pass wheels 0,1,4,5 with 1 beside SET_VEHICLE_CAN_DEFORM_WHEELS(0)."
}
```
