---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_IDLE

```c
// 0x55884961C95B8932
BOOL _GET_IS_VEHICLE_IDLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83A80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_IDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> component 144eb34d0 flags +0x10: true when bit 1 or bit 3 is set and bit 4 is clear (0x37092468DD860B52 tests bit 1/bit 3 alone); a gamemodes check ORs it with 0x481800777FFB3580; after GET_IS_VEHICLE_ENGINE_RUNNING"
}
```
