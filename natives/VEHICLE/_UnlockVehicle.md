---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _UNLOCK_VEHICLE

```c
// 0x658EC017F69F28BD
void _UNLOCK_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A96A80",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_UNLOCK_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> FUN_144a98f30: zeroes 16 bytes at component FUN_144db7a10 +0x230 (a guid-sized value); scripts call it on the player's current or last vehicle after the REMOVE_VEHICLE_ native 0x52D51748927C61DD; bracket after _TRY_START_COOLDOWN, before USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE; words from the earlier estimate"
}
```
