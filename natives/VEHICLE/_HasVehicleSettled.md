---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _HAS_VEHICLE_SETTLED

```c
// 0x13D369A3CA56FC2B
BOOL _HAS_VEHICLE_SETTLED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A884D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "vehicle physics instance (+0xec/+0xd0) level object state via 1451eb740 equals 1 or 2 (inactive/fixed, i.e. asleep); script starts a timer when true",
 "estimate": "VEHICLE::_HAS_VEHICLE_SETTLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 142e354d0 physics instance (+0xec, +0xd0) level state via 1451eb740 equal to 1 or 2 (inactive or fixed); the script requires IS_VEHICLE_STOPPED first; HAS_VEHICLE_GOT_PROJECTILE_ATTACHED < it < HAS_WEAPON_*"
}
```
