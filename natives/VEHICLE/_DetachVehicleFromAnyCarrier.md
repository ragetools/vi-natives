---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DETACH_VEHICLE_FROM_ANY_CARRIER

```c
// 0xC6FD67CD328ED51C
void _DETACH_VEHICLE_FROM_ANY_CARRIER(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A806F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_DETACH_VEHICLE_FROM_ANY_CARRIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) void: 143867e50 takes the vehicle's attach parent (144dc3fe0 +0x40), its attachment component 144e4f2e0 +0xb0 gadget, walks its list (+0xd00 count, 0x90 stride) and sets +0x91=1 on the entry whose +0x88 is this vehicle: a multi-slot carrier gadget, not the tow arm (+0xd8) or trailer (+0x88); sorts between DETACH_VEHICLE_FROM_ANY_CARGOBOB and DETACH_VEHICLE_FROM_ANY_TOW_TR"
}
```
