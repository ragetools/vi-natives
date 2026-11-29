---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_STALLED

```c
// 0x422CD0CBFB0FA862
void _SET_VEHICLE_STALLED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A94840",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_STALLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> FUN_144a9c310: component FUN_1408a1820 byte +0x10 |= 0x80 and FUN_1404d5710(comp, 600000) (a 10-minute timer); used on wrecked or accident vehicles beside SET_TRANSPORT_CONFIG_FLAG; bracket SHOOT_AT_TARGET..STAYS_FROZEN_WHEN_CLEANED_UP; words guessed"
}
```
