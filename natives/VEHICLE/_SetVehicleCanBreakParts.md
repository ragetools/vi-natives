---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_BREAK_PARTS

```c
// 0x5F3B5E8B3A87F93A
void _SET_VEHICLE_CAN_BREAK_PARTS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B79320",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_BREAK_PARTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, bool; damage component 0x15 byte +0x2b0 bit 0 = !arg; called with SET_VEHICLE_WHEELS_CAN_BREAK(0) and SET_DISABLE_VEHICLE_PETROL_TANK_DAMAGE; what bit 0 controls is not established"
}
```
