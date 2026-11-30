---
ns: GRAPHICS
aliases: ["START_PARTICLE_FX_NON_LOOPED_AT_COORD"]
confidence: rage.tools exe-ghidra-medium
---
## _TRIGGER_PARTICLE_FX_NON_LOOPED_AT_COORD

```c
// 0xAEF262DAD70A4BA1
int _TRIGGER_PARTICLE_FX_NON_LOOPED_AT_COORD(int effectName, Vector3 coords, Vector3 rot, float scale, BOOL xAxis, BOOL yAxis, BOOL zAxis, BOOL p7, int p8);
```

## Parameters
* **effectName**:
* **coords**:
* **rot**:
* **scale**:
* **xAxis**:
* **yAxis**:
* **zAxis**:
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
 "evidence": "143c222e0 calls the trigger core shared only with _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY(_BONE) with no entity; scripts call it after USE_PARTICLE_FX_ASSET with fx hash, coords, rot, scale; returns 0; sorts before ..._ON_ENTITY_BONE",
 "estimate": "GRAPHICS::START_PARTICLE_FX_NON_LOOPED_AT_COORD",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among STOP_PARTICLE_FX_LOOPED < STOP_ROUTE_IN_GPS_SLOT < SUPPRESS_AGITATION_EVENTS_NEXT_FRAME < SUPPRESS_SHOCKING_EVENTS_NEXT_FRAME < START_PARTICLE_FX_NON_LOOPED_AT_COORD < TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE < TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY < UNPIN_MAP_ENTITY < UNREGISTER_ENTITY_EVENT_HANDLER; "
}
```
