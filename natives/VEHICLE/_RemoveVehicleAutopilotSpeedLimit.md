---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_VEHICLE_AUTOPILOT_SPEED_LIMIT

```c
// 0x56E97964CDFBF2A6
void _REMOVE_VEHICLE_AUTOPILOT_SPEED_LIMIT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2280",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_REMOVE_VEHICLE_AUTOPILOT_SPEED_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_1444f1e50: vehicle component 0x2c (FUN_144fe39f0) +0x78 task tree, FUN_1408a3b20(..,0x1e2) finds vehicle task 0x1e2, FUN_144a0e510 sets bit 1 of +0x25c (and flag 0x40000 at +0x270 on a 0x1d2 child); one call, right after 0xB79C (autopilot) with mode 4 at 256.0f; noun is a guess; sorts after _REMOVE_PROP_FROM_MINIMAP, before _REQUEST_CARRIABLE_CONFIG"
}
```
