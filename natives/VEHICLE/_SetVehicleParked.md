---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PARKED

```c
// 0x25E1A7CCE49C0CF5
void _SET_VEHICLE_PARKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94110",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_PARKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_145e8b450: CVehicle FUN_140d35050, component FUN_144ec2d10(+0x9c) byte +0x14c = bool; scripts set it with SET_VEHICLE_HANDBRAKE, FREEZE_ENTITY_POSITION, SET_VEHICLE_DOORS_LOCKED(10), transport flag 60 and after STOP_BRINGING_VEHICLE_TO_HALT; 0x2BDACD959D4223F0 reads the same component; bracket ON_GROUND_PROPERLY..PETROL_TANK_HEALTH; word guessed"
}
```
