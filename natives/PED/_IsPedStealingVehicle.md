---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_STEALING_VEHICLE

```c
// 0xBE80DABA3149E5B4
BOOL _IS_PED_STEALING_VEHICLE(Ped p0, Vehicle p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF63C0",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Ped has the vehicle-entry component, vehicle has seats, ped is entering this vehicle and not in it, and 144fc0db0 finds it owned/driven by another ped or player; sorts after 0xEA1A | third blind reading agrees: _IS_PED_STEALING_VEHICLE"
}
```
