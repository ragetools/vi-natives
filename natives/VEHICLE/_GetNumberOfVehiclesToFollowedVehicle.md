---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_VEHICLES_TO_FOLLOWED_VEHICLE

```c
// 0x6B577B79D6CBA4DA
int _GET_NUMBER_OF_VEHICLES_TO_FOLLOWED_VEHICLE(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A84E80",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_NUMBER_OF_VEHICLES_TO_FOLLOWED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle a, vehicle b, int max) -> int: walks the driver component 144e24670 +0x94 handle chain of a (pool DAT_14abbe8c8) up to max steps and returns the step at which b is reached, -1 otherwise; after GET_NUMBER_OF_VEHICLE_DOORS"
}
```
