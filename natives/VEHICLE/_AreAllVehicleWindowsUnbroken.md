---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _ARE_ALL_VEHICLE_WINDOWS_UNBROKEN

```c
// 0x21198AC5880B28AC
BOOL _ARE_ALL_VEHICLE_WINDOWS_UNBROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7EB30",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: NOT 140823cf0, which is true when any entry of a u16-counted int array (+0x128/+0x130) of vehicle component 1450bb780 is non-zero; scripts use it with deformation < 0.1 as an undamaged check; part guessed | blind second reading: _ARE_ALL_VEHICLE_WINDOWS_UNTOUCHED"
}
```
