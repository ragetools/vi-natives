---
ns: VEHICLE
aliases: ["_SET_CLEAR_VEHICLE_DAMAGE_STATE"]
confidence: rage.tools estimate low
---
## _SET_CLEAR_FREEZE_WAITING_ON_COLLISION_ONCE_PLAYER_ENTERS

```c
// 0x46E0930180CA6E6F
void _SET_CLEAR_FREEZE_WAITING_ON_COLLISION_ONCE_PLAYER_ENTERS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8EAB0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_CLEAR_FREEZE_WAITING_ON_COLLISION_ONCE_PLAYER_ENTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool ignored): calls the SET_VEHICLE_FIXED-shared routine that resets damage component 0x15 and re-registers the vehicle's physics components; scripts call it with 0 beside SET_VEHICLE_STRONG and CAN_BE_VISIBLY_DAMAGED(0)."
}
```
