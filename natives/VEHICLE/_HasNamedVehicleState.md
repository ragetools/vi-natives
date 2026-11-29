---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_NAMED_VEHICLE_STATE

```c
// 0xFC9D0AD97D30A03C
BOOL _HAS_NAMED_VEHICLE_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A88110",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_NAMED_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) -> bool: component 144e9dbe0 list +0x6c/+0x70 contains the hash (143d1ddc0); scripts then call 0x7DA10FE89C13A666(veh, hash, 0, 0), which clears it (wave3 _CLEAR_NAMED_VEHICLE_STATE)"
}
```
