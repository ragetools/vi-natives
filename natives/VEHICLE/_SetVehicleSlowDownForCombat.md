---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SLOW_DOWN_FOR_COMBAT

```c
// 0x93B1AD06A957D264
void _SET_VEHICLE_SLOW_DOWN_FOR_COMBAT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A946C0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SLOW_DOWN_FOR_COMBAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> driver AI component 0x30011 (FUN_144e24670) bitset +0x14 bit 4, change notified with code 0x24 (=32+bit); one program; bracket SET_VEHICLE_SIREN..0x8604; meaning of the bit not read"
}
```
