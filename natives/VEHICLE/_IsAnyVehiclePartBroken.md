---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ANY_VEHICLE_PART_BROKEN

```c
// 0x7B709051A1569264
BOOL _IS_ANY_VEHICLE_PART_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A888E0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_VEHICLE_PART_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle with type byte +0xfa == 1 -> 143827bf0 walks the archetype part list (+0x70, count +0x78, stride 0xc), true when any part tests broken (140a57b70/140a57bc0); introboatchase requires it false; between IS_AMMO_VALID and IS_BIG_VEHICLE"
}
```
