---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ANY_ELEVATOR_BROKEN

```c
// 0x07B4887FF02E094C
BOOL _IS_ANY_ELEVATOR_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88760",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_ELEVATOR_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only (+0xfa == 1), 143827d10 walks part array +0x20/+0x28 (stride 0xc) of 140a57c20 and is true when any part tests broken (140a57bc0: fragment child map +0x180 entry == -1); the part word follows wave4/x29's guess for +0x20; must sort before IS_ANY_PED_RAPPELLING_FROM_HELI"
}
```
