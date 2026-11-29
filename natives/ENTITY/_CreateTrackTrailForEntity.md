---
ns: ENTITY
aliases: ["_CREATE_FOOTPATH_TRAIL"]
confidence: rage.tools estimate low
---
## _CREATE_TRACK_TRAIL_FOR_ENTITY

```c
// 0xCDE1A593D6456087
BOOL _CREATE_TRACK_TRAIL_FOR_ENTITY(Entity p0, int p1, BOOL p2, float p3, float p4, BOOL p5, float p6, float p7, float p8, float p9, BOOL p10, BOOL p11);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:

## Return value

## Research
```json
{
 "rva": "0x03C06D60",
 "calls": 6,
 "arg_cells": 13,
 "return_cells": 1,
 "estimate": "ENTITY::_CREATE_TRACK_TRAIL_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, waypoint-recording hash, BOOL, f, f, BOOL, ...) -> bool: 143c35520 sets bit 4 of +0xe4c (FUN_144fa1860) when the last flag is set, registers the entity in manager DAT_14a922bd0 (1400158e0) and starts 142787680 with the hash; callers check GET_IS_WAYPOINT_RECORDING_LOADED first and pair it with the estimate _ADD_ENTITY_TRACKING_TRAILS; TRACK_ sorts below CREATE_TRACKED_POIN"
}
```
