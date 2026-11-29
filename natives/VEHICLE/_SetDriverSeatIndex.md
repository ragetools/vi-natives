---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## _SET_DRIVER_SEAT_INDEX

```c
// 0x1A527EDDB4568D2F
void _SET_DRIVER_SEAT_INDEX(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF88D0",
 "calls": 41,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_DRIVER_SEAT_INDEX",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_AUDIO_FLAG < SET_CHARACTER_STAT_VALUE < SET_CONVERSATION_SINGLE_LINE < SET_ENABLE_SPEED_RESTRAIN_FOR_WAYPOINT_RECORDING_LEADER < SET_DRIVER_SEAT_INDEX < SET_ENTITY_FOR_NULL_CONV_PED < SET_GRASS_CULL_SPHERE < SET_HORN_ENABLED < STOP_PED_SPEAKING; 144c03c20: vehicle seat component byte +0x40 = seat+1, for seat -1 or 0 only, when neither seat is occupied (144"
}
```
