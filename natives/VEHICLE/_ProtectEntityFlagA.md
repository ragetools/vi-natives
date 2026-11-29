---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _PROTECT_ENTITY_FLAG_A

```c
// 0x211100CAE409CC8F
void _PROTECT_ENTITY_FLAG_A(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C6B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_PROTECT_ENTITY_FLAG_A",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 141b2c4a0(vehicle, 0x3e, bool, 0): entity component 0x15 (145049640) flag 0x3e; byte-identical to 0x23A7A4429A41EACE (same helper 144aa5820); mission vehicle setup beside SET_VEHICLE_STRONG/SET_VEHICLE_DOORS_LOCKED with 1; flag meaning unknown"
}
```
