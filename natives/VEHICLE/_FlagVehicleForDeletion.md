---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _FLAG_VEHICLE_FOR_DELETION

```c
// 0x696CF6284BD35199
void _FLAG_VEHICLE_FOR_DELETION(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A81670",
 "calls": 43,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&vehicle): 141d291e0(veh,1) checks the owning script handler, releases it (140b82db0) and 1409ea7e0 pushes it on the deferred-delete queue (lock bit +0x6a4, queue 14a4a0410), then zeroes the handle; scripts use it as cleanup mode 4 beside DELETE_VEHICLE/SET_VEHICLE_AS_NO_LONGER_NEEDED; first handler after EXPLODE_VEHICLE"
}
```
