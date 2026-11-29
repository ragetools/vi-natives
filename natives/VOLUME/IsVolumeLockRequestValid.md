---
ns: VOLUME
aliases: ["_IS_VOLUME_LOCK_REQUEST_VALID_2"]
confidence: rage.tools estimate medium
---
## IS_VOLUME_LOCK_REQUEST_VALID

```c
// 0x594E7932095759AD
BOOL IS_VOLUME_LOCK_REQUEST_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AC30",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VOLUME::IS_VOLUME_LOCK_REQUEST_VALID",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among IS_VEHICLE_STUCK_TIMER_UP < IS_VEHICLE_TYRE_BURST < IS_VEHICLE_WHEEL_DESTROYED < IS_VEHICLE_WINDOW_INTACT < IS_VOLUME_LOCK_REQUEST_VALID < IS_VEHICLE_WRECKED < IS_WAYPOINT_PLAYBACK_GOING_ON_FOR_PED < IS_WAYPOINT_PLAYBACK_GOING_ON_FOR_VEHICLE < IS_WEAPON_A_GUN; RDR2 name, (int) -> BOOL: volume lock manager DAT_14a4bbff8 (as in _GET_VOLUME_LOCK_REQUEST_FAILURE_R"
}
```
