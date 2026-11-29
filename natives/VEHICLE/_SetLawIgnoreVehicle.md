---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LAW_IGNORE_VEHICLE

```c
// 0xA8021EF79500BB16
void _SET_LAW_IGNORE_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90190",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LAW_IGNORE_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> vehicle flag component 0x30011 (144e24670) +0x14 bit10, notify flag index 0x2a (SET_VEHICLE_SIREN writes the same set, index 0x45); callers set it with VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_SPEED and anim events; meaning unknown, name only placed to fit (SET_HELI_RESIST_TO_EXPLOSION..0x1B34698A7F7E8794)"
}
```
