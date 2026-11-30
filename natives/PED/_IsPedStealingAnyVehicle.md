---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_STEALING_ANY_VEHICLE

```c
// 0xEA1AD4B9D17F9CB9
BOOL _IS_PED_STEALING_ANY_VEHICLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6340",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Takes the vehicle the ped is entering (140a88ac0) and runs the same theft test 0xBE80 runs for a given vehicle (14385dbb0: ped not in it, driver/owner checks 144fc0db0); sorts IsPedSittingInVehicle..IsPedTryingToEnterALockedVehicle | third blind reading agrees: _IS_PED_STEALING_ANY_VEHICLE"
}
```
