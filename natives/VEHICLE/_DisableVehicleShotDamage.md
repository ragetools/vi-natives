---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_SHOT_DAMAGE

```c
// 0x5301BE5AE8740118
void _DISABLE_VEHICLE_SHOT_DAMAGE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A809F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_SHOT_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: sets bit 5 of +0x224 of vehicle component 144db7a10; set to 1 on armoured and robbery vehicles beside SET_VEHICLE_CAN_BE_VISIBLY_DAMAGED(0) and SET_VEHICLE_STRONG(1); bracket DISABLE_VEHICLE_PETROL_TANK_FIRES..0x2028 (_DISABLE_VEHICLE_TRAFFIC_AVOIDANCE, wave 3); which damage it blocks is a guess"
}
```
