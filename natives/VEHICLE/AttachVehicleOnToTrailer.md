---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## ATTACH_VEHICLE_ON_TO_TRAILER

```c
// 0x239E7047ECACEBD3
void ATTACH_VEHICLE_ON_TO_TRAILER(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A7EF50",
 "calls": 40,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::ATTACH_VEHICLE_ON_TO_TRAILER",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, trailer, int) -> 141b2bcc0 (slot +0xb0 of 144e4f2e0, other vehicle via 144dc3fe0); call sites put a boat/car (0x39303A25) on trailer 0xAE727218 right next to ATTACH_VEHICLE_TO_TRAILER(truck, trailer); sorts before ATTACH_VEHICLE_TO_CARGOBOB; GTA V's 12 parameters are cut to 3 here"
}
```
