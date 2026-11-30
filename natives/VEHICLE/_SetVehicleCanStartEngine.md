---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_STALL"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_START_ENGINE

```c
// 0x04EAE2A0D72C38BF
void _SET_VEHICLE_CAN_START_ENGINE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92570",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_START_ENGINE",
 "estimate_confidence": "low",
 "estimate_evidence": "Component 0x26 flags +0x10 bit 0 = !bool; scripts pass 0 with SET_VEHICLE_UNDRIVEABLE, engine off, doors locked and vehicle-proofing setups; meaning guessed from those call sites"
}
```
