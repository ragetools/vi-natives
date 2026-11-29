---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## SET_BOAT_IGNORE_LAND_PROBES

```c
// 0x5CFCF7E3AD0088ED
void SET_BOAT_IGNORE_LAND_PROBES(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E6E0",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::SET_BOAT_IGNORE_LAND_PROBES",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (veh,bool): boat comp 144f80af0 +0x7e8 bit 7 = bool when the model passes 14193a2b0; always called with SET_BOAT_ANCHOR; the only list name in (SET_BOAT_DISABLE_AVOIDANCE,SET_BOAT_LOW_LOD_ANCHOR_DISTANCE), GTA V (vehicle, toggle)",
 "scripthook_vi_guess": "SET_BOAT_IGNORE_LAND_PROBES",
 "scripthook_vi_confidence": "inferred-medium"
}
```
