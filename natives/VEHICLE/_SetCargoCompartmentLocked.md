---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_CARGO_COMPARTMENT_LOCKED

```c
// 0xD1CDEF5332C972AB
void _SET_CARGO_COMPARTMENT_LOCKED(Vehicle p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8E9E0",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(veh,bool,int -1): 144aa3480 (no decompile; vehicle resolver then 144f1bf10/144ed5a70); scripts call (v,0,-1) beside _SET_CARGO_COMPARTMENT_OPEN(v,0,0,-1) and (v,1,-1) right before SET_VEHICLE_INDIVIDUAL_DOORS_LOCKED(v,5,2); sorts (SET_CAN_ADJUST_GROUND_CLEARANCE,_SET_CARGO_COMPARTMENT_OPEN)"
}
```
