---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_BE_STUCK_CHECKED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_BE_COMMANDEERED

```c
// 0x59D3075D3CDA5945
void _SET_VEHICLE_CAN_BE_COMMANDEERED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92150",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_BE_COMMANDEERED",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit 26 of the vehicle-use component flags (same component as door-lock/fleeing-peds natives); introairboat toggles it together with SET_VEHICLE_IS_CONSIDERED_BY_PLAYER and SET_VEHICLE_CAN_BE_USED_BY_FLEEING_PEDS",
 "scripthook_vi_guess": "SET_VEHICLE_BURNOUT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
