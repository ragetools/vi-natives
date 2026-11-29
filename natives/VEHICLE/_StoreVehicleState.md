---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _STORE_VEHICLE_STATE

```c
// 0x22F74E670A7452D6
unsigned int _STORE_VEHICLE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A95AA0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: 144a9a720 -> 14594b040(veh, 0x1000000fc): allocates a 0xe0-byte record, derives a fresh random id (144e4ba80/144e523e0, retried until 14594b130 says unused), fills it from the vehicle with mask 0x1000000fc (141c729d0), appends it to list 14a4b9c30 and returns the id; robbergetawaydriver stores two vehicles' results; sorts after _STOP_VEHICLE_HORN"
}
```
