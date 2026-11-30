---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium-official
---
## ATTACH_VEHICLE_ON_TO_TRAILER

```c
// 0x239E7047ECACEBD3
void ATTACH_VEHICLE_ON_TO_TRAILER(Vehicle p0, Vehicle trailer, int slot);
```

## Parameters
* **p0**:
* **trailer**:
* **slot**:

## Research
```json
{
 "rva": "0x04A7EF50",
 "calls": 40,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(vehicle, trailer, int) -> 141b2bcc0(trailer, vehicle, 1, int, 0): trailer's attachment slot +0xb0 (component 144e4f2e0), shared with ATTACH_VEHICLE_TO_TRAILER; scripts put a boat/car on a trailer with -1 when not attached; GTA V name, fewer args than GTA V",
 "estimate": "VEHICLE::ATTACH_VEHICLE_ON_TO_TRAILER",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, trailer, int) -> 141b2bcc0 (slot +0xb0 of 144e4f2e0, other vehicle via 144dc3fe0); call sites put a boat/car (0x39303A25) on trailer 0xAE727218 right next to ATTACH_VEHICLE_TO_TRAILER(truck, trailer); sorts before ATTACH_VEHICLE_TO_CARGOBOB; GTA V's 12 parameters are cut to 3 here"
}
```
