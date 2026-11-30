---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_PICKUP_ARM_LOCKED

```c
// 0x5B8FBCE89C08F648
void _SET_VEHICLE_PICKUP_ARM_LOCKED(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A941D0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Only for tow-truck style vehicles: attachment component arm object byte +0x125 = bool; one program sets 1 during an anim scene | blind second reading: _SET_VEHICLE_PICKUP_ARM_LOCKED"
}
```
