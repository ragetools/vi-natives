---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ANY_RUDDER_BROKEN

```c
// 0xBA26F0546829725B
BOOL _IS_ANY_RUDDER_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88880",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_RUDDER_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only, 140a57af0 walks part array +0x60/+0x68 with the same any-broken test; scripts use it as the fallback of 0x7B70 (array +0x70); the part word is a guess; before _IS_ANY_VEHICLE_PART_BROKEN / IS_BIG_VEHICLE"
}
```
