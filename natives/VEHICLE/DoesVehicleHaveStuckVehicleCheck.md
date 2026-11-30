---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## DOES_VEHICLE_HAVE_STUCK_VEHICLE_CHECK

```c
// 0x8D195A833E7B9681
BOOL DOES_VEHICLE_HAVE_STUCK_VEHICLE_CHECK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80FB0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: 141fbba70(veh,0) gives the vehicle id, then 1429e2ba0 / 1429e24f0 search the two stuck-check tables (SIMD compare against DAT_14a4a7ed0..); every call site calls REMOVE_VEHICLE_STUCK_CHECK when it is true, near IS_VEHICLE_STUCK_TIMER_UP; sorts between DOES_VEHICLE_HAVE_ROOF and 0x73EC; CONFLICT: the name is held by 0xDDA4BF37298E2A5D at 0x44C0190 (model-verified-medium), whose h"
}
```
