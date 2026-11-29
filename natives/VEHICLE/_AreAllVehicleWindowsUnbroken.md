---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_VEHICLE_WINDOWS_UNBROKEN

```c
// 0x21198AC5880B28AC
BOOL _ARE_ALL_VEHICLE_WINDOWS_UNBROKEN(Entity p0);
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
 "estimate": "VEHICLE::_ARE_ALL_VEHICLE_WINDOWS_UNBROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle) -> bool: FUN_14132fa00 returns NOT FUN_140823cf0, which reports any non-zero entry in a u16-counted array (+0x130 count, +0x128 data) of a vehicle component (FUN_1450bb780); scripts treat false as damaged by the player; the shipped ARE_ALL_VEHICLE_WINDOWS_INTACT neighbour 0x5BC35F59 first checks vehicle type +0xFA == 1, so this handler may be the real one; sorts "
}
```
