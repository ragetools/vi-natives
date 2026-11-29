---
ns: GRAPHICS
confidence: rage.tools estimate medium
---
## START_PARTICLE_FX_NON_LOOPED_AT_COORD

```c
// 0xAEF262DAD70A4BA1
int START_PARTICLE_FX_NON_LOOPED_AT_COORD(int p0, Vector3 p1, Vector3 p2, float p3, BOOL p4, BOOL p5, BOOL p6, BOOL p7, int p8);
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

## Return value

## Research
```json
{
 "rva": "0x03C178A0",
 "calls": 58,
 "arg_cells": 11,
 "return_cells": 1,
 "estimate": "GRAPHICS::START_PARTICLE_FX_NON_LOOPED_AT_COORD",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among STOP_PARTICLE_FX_LOOPED < STOP_ROUTE_IN_GPS_SLOT < SUPPRESS_AGITATION_EVENTS_NEXT_FRAME < SUPPRESS_SHOCKING_EVENTS_NEXT_FRAME < START_PARTICLE_FX_NON_LOOPED_AT_COORD < TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE < TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY < UNPIN_MAP_ENTITY < UNREGISTER_ENTITY_EVENT_HANDLER; "
}
```
