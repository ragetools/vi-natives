---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_DRIVER_SEAT_INDEX

```c
// 0x6CAB093019D8AB2F
int _GET_DRIVER_SEAT_INDEX(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3F30",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144c08990: vehicle seat component (144eb3780) byte +0x40 minus 1; scripts call GET_PED_IN_VEHICLE_SEAT(veh, 6CAB(veh)); setter 1A52 accepts only -1/0 and writes the same byte; 7582 swaps the occupants of that seat"
}
```
