---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_TRAFFIC_AVOIDANCE

```c
// 0x2028E822EB5D2B44
void _DISABLE_VEHICLE_TRAFFIC_AVOIDANCE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80AB0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_TRAFFIC_AVOIDANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) toggles bit 28 of +0x10 of the driver-AI component 0x30011 (144e24670) with a change callback, same pattern as SET_VEHICLE_WILL_FORCE_OTHER_VEHICLES_TO_STOP (bit 9); set while the vehicle is inside a volume; follows the DISABLE_VEHICLE_* run (listed as SET_DISABLE_*) so DISABLE_ is the likely verb; noun guessed"
}
```
