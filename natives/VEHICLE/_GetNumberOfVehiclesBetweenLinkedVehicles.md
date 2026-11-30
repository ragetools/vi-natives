---
ns: VEHICLE
aliases: ["_GET_NUMBER_OF_VEHICLES_TO_FOLLOWED_VEHICLE"]
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_VEHICLES_BETWEEN_LINKED_VEHICLES

```c
// 0x6B577B79D6CBA4DA
int _GET_NUMBER_OF_VEHICLES_BETWEEN_LINKED_VEHICLES(Entity p0, Entity p1, int p2);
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
 "estimate": "VEHICLE::_GET_NUMBER_OF_VEHICLES_BETWEEN_LINKED_VEHICLES",
 "estimate_confidence": "low",
 "estimate_evidence": "walks the handle chain at component 144e24670 +0x94 from the first vehicle up to maxSteps and returns the step at which the second vehicle is reached, -1 otherwise; scripts pass 2 alongside IS_VEHICLE_STOPPED"
}
```
