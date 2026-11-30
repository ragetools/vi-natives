---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_ALL_VEHICLE_TAGS

```c
// 0x6701043B76F92249
void _GET_ALL_VEHICLE_TAGS(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81BE0",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, &int[]) fills a script array with the hashes in the set at +0x680 of component 144db6340; scripts loop it for tags \"motorbike\"/\"big\" and pair it with 0x1A15286F2D390FFA(veh, tags); sorts after GET_ALL_ before GET_AMMO_"
}
```
