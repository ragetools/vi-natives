---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _GET_VEHICLE_WHEELS_CAN_BREAK

```c
// 0xB2A7B40FB307E3DD
BOOL _GET_VEHICLE_WHEELS_CAN_BREAK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A874A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: wheels component 14515d910, byte +0x11 bit 2 clear; SET_VEHICLE_WHEELS_CAN_BREAK (144a9b680) sets/clears dword +0x10 bit 0x400 inverted; the script checks it before SET_VEHICLE_WHEELS_CAN_BREAK(0); WHEEL_COUNT < WHEELS_CAN_BREAK"
}
```
