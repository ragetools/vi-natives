---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_PILOT_ASSIST

```c
// 0xA27BA470752F9564
void _DISABLE_VEHICLE_PILOT_ASSIST(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_PILOT_ASSIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: sets bit 7 of +0x10 of component 145299740 (the per-vehicle AI/flight settings: SET_VEHICLE_DISABLE_HEIGHT_MAP_AVOIDANCE sets bit 0, 0x1B34698A7F7E8794 writes +0x22c for planes) and fires its change callback (+0x30)(+0x18, 7); the drone script calls it with 1 next to 0x12200912 (bit 8) when it renders the drone camera; the SET_DISABLE_VEHICLE_* trio before it "
}
```
