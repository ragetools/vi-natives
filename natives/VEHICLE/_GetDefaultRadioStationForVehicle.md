---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_DEFAULT_RADIO_STATION_FOR_VEHICLE

```c
// 0xBAA8C2B9A8A70C35
int _GET_DEFAULT_RADIO_STATION_FOR_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3EC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_DEFAULT_RADIO_STATION_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> hash: builds the vehicle's audio settings (FUN_14037d980/FUN_14037e810, reads vehicle inventory component 0x1E) and FUN_142464850 returns a random entry of its hash list (+0x34 count, +0x38 array); that it is a radio station is a guess"
}
```
