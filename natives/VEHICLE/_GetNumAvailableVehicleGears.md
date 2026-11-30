---
ns: VEHICLE
aliases: ["_GET_NUM_ACTIVE_VEHICLE_COUNTER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_NUM_AVAILABLE_VEHICLE_GEARS

```c
// 0x5480F51BCA4DD119
int _GET_NUM_AVAILABLE_VEHICLE_GEARS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84C90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> transmission-like component 145056860 (shared with _SET_VEHICLE_MAXIMUM_AND_MINIMUM_GEAR) int +0xE4, 0 when none; clubvideo passes the result straight to _SET_VEHICLE_MAXIMUM_AND_MINIMUM_GEAR | third blind reading agrees: _GET_NUM_AVAILABLE_GEARS"
}
```
