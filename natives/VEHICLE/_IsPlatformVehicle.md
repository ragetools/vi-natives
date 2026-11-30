---
ns: VEHICLE
aliases: ["_IS_PLAYER_VEHICLE_MODEL_RESTRICTED"]
confidence: rage.tools estimate low
---
## _IS_PLATFORM_VEHICLE

```c
// 0x5410392A22E7E34D
BOOL _IS_PLATFORM_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6640",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_PLATFORM_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "144c064f0: vehicle model info (+0x20 -> +0x5c) flag 144fc6490 or +0x41a bit 0x40; scripts return it when the vehicle has < 2 free seats (passengers can ride anyway), same model flag 98D2 checks for riders"
}
```
