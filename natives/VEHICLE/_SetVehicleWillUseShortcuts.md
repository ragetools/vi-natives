---
ns: VEHICLE
aliases: ["_SET_VEHICLE_WITNESS_REPORTS_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_WILL_USE_SHORTCUTS

```c
// 0x653CCE72EB25BF95
void _SET_VEHICLE_WILL_USE_SHORTCUTS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95070",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_WILL_USE_SHORTCUTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component (also reached by STOP_ENTITY_FIRE) dword +0x254 bit 16 = bool; siblings use bits 5/7; one heist script clears it (0) at cleanup beside SET_ENTITY_PROOFS. Noun is a guess."
}
```
