---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SUPPORTS_VEHICLE_CUSTOMIZATION

```c
// 0xD7975CEE62DF45D9
BOOL _SUPPORTS_VEHICLE_CUSTOMIZATION(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A95B00",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_SUPPORTS_VEHICLE_CUSTOMIZATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns bit 3 of byte +0x12 of a vehicle component (SharedBy58); scripts test it on the player's vehicle, beside on-screen/occlusion checks, before offering an interaction. Noun is a guess."
}
```
