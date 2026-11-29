---
ns: ENTITY
aliases: ["SET_ENTITY_TRAFFICLIGHT_OVERRIDE"]
confidence: rage.tools estimate low
---
## _SET_TRAFFIC_INTERACTION_MODE

```c
// 0xB47B9FED1E77D95E
void _SET_TRAFFIC_INTERACTION_MODE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16770",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_TRAFFIC_INTERACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int 0..3) -> 143c234b0 writes bits 16-17 of entity +0xb0; scripts set 0 and 3 around VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_SPEED on a recorded vehicle; field meaning unknown; bracket SET_TRACKED_POINT_INFO..SET_TRANSITION_OUT_OF_TIMECYCLE_MODIFIER",
 "scripthook_vi_guess": "SET_ENTITY_TRAFFICLIGHT_OVERRIDE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
