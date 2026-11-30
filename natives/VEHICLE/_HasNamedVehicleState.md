---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _HAS_NAMED_VEHICLE_STATE

```c
// 0xFC9D0AD97D30A03C
BOOL _HAS_NAMED_VEHICLE_STATE(Vehicle p0, int p1);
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
 "estimate_evidence": "vehicle component list (+0x6c count, +0x70 entries of 0x28) holds an entry whose +8 -> +0x10 equals the hash; scripts then call 0x7DA10FE89C13A666(veh, hash, 0, 0) to clear it"
}
```
