---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_STALL

```c
// 0x04EAE2A0D72C38BF
void _SET_VEHICLE_CAN_STALL(Entity p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_STALL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9e7c0: component 0x26 (1408a1820) +0x10 bit 0 = !bool; set 1 beside SET_VEHICLE_KEEP_ENGINE_ON_WHEN_ABANDONED, 0 in vehicle-proofing setups beside SET_DISABLE_VEHICLE_PETROL_TANK_DAMAGE / SET_VEHICLE_STRONG; meaning guessed"
}
```
