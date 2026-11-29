---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_VARIATION_HASHES

```c
// 0x7EB4D8252084C7E1
BOOL _ADD_VEHICLE_VARIATION_HASHES(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7E7C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_ADD_VEHICLE_VARIATION_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int array) -> bool: entity via 14133bbd0, its component 144f39fd0; every array element goes through 142551070 into a 0x28-capacity list applied by 143b16cb0; true when applied; shared copies an array before calling; between ADD_VEHICLE_UPSIDEDOWN_CHECK and 0x6442"
}
```
