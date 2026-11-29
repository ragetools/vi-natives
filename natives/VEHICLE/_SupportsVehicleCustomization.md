---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SUPPORTS_VEHICLE_CUSTOMIZATION

```c
// 0xD7975CEE62DF45D9
BOOL _SUPPORTS_VEHICLE_CUSTOMIZATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A95B00",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_SUPPORTS_VEHICLE_CUSTOMIZATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: component 0x12 (FUN_1450572a0) byte +0x12 bit 3; scripts test it on the player's vehicle before offering an interaction; after STOP_VEHICLE_HORN and 0x22F7, before TASK_FOLLOW_WAYPOINT_RECORDING_ADVANCED; words from the earlier estimate only"
}
```
