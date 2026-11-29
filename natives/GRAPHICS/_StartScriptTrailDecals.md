---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _START_SCRIPT_TRAIL_DECALS

```c
// 0x08FF8E6019BAF963
void _START_SCRIPT_TRAIL_DECALS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C17130",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_START_SCRIPT_TRAIL_DECALS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float, passed as a raw cell) -> 143c22d30: decal type 0x1dfef7ef looked up by 14105fd30(type,0,3), then 1439d2510(2, 0, id, value, -1), the core START_PETROL_TRAIL_DECALS(float) also calls; one script passes 3.0 after WAYPOINT_RECORDING_GET_CLOSEST_WAYPOINT; decal kind unidentified; START_SCRIPT_FIRE < x < _START_SCRIPTED_GPS_ROUTE (START_SCRIPT_T < START_SCRIPTED)"
}
```
