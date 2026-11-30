---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _VEHICLE_IS_TOW_TRUCK

```c
// 0xD972C27B2C02FCC7
BOOL _VEHICLE_IS_TOW_TRUCK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96DC0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: 144a98bb0 -> 1438663c0: attachment component 144e4f2e0, tow arm +0xd8 present and bit 2 of +0x121; both callers read GET_ENTITY_ATTACHED_TO_TOW_TRUCK on the vehicle when it is true"
}
```
