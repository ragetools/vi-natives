---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE

```c
// 0x54D905CE96338FCF
void _SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE(Entity p0, BOOL p1, float p2, Vector3 p3, Entity p4, float p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044C3170",
 "calls": 39,
 "arg_cells": 10,
 "return_cells": 0,
 "estimate": "TASK::_SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool, float, vec, vec, float, int) -> FUN_1444ee800: only vehicle type byte +0xFA == 5 (heli: the same vehicles get SET_HELI_BLADES_SPEED), sets driver-AI bit 21 (0x30011 +0x14), then on vehicle-AI task 0x1ff (waypoint playback, used with GET_VEHICLE_WAYPOINT_PROGRESS) flag +0x368 bit 0 and speed +0x5f4; must sort between SET_FLEEING_VEHICLES_USE_SWITCHED_OFF_NODES and SE"
}
```
