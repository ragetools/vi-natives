---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PETROL_CAPACITY_AND_LEVEL

```c
// 0x9D3825FF88C2ACF0
void _GET_VEHICLE_PETROL_CAPACITY_AND_LEVEL(Vehicle p0, Vector3* p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A86FC0",
 "calls": 39,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "CVehicle -> component 0x12 tank array (+0xc4 count, +0xc8, stride 0x14): sum of field +0 and sum of field +4 into two floats; scripts treat level/capacity >= 0.99 as full and refill to 0.2 via 0x27AF2B2CB362AC7B next to SET_DISABLE_VEHICLE_PETROL_TANK_FIRES; PETROL_C < PETROL_TANK_HEALTH"
}
```
