---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CAN_DRIVE_VEHICLE

```c
// 0xF6534AAD44D4B5D5
BOOL _CAN_DRIVE_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F5A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_CAN_DRIVE_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> int: thunk 144ff8b20 on the vehicle's ECS id; one script; between 0x78E8 and 0xC19A, below CAN_PED_EQUIP_; guessed"
}
```
