---
ns: VEHICLE
aliases: ["GET_VEHICLE_COLOURS"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_DIMENSIONS

```c
// 0x9CD285459F2C40F9
void _GET_VEHICLE_DIMENSIONS(Vehicle p0, int* p1, int* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A86340",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle, &min, &max) -> 144aac130: CVehicle matrix +0x40..+0x70, 1412b75c0 writes the bounding box corners; scripts take max-min as the size (length >= 7, limits 6.5/2.7/2.4); the bracket GET_VEHICLE_CLASS..GET_VEHICLE_DIRT_LEVEL rules out GTA V's GET_VEHICLE_SIZE",
 "scripthook_vi_guess": "GET_VEHICLE_COLOURS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
