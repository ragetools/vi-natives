---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_JETSKI_IN_WATER

```c
// 0xB3E191FB51F0E95F
BOOL _IS_JETSKI_IN_WATER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88FB0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_JETSKI_IN_WATER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> vehicle component 0x1A (140575280), 143cfe800: true when every element (+0x14 count) passes its check (+8 bit 2 -> vfunc +0x50); introboatchase requires it with IS_VEHICLE_DRIVEABLE and 0x4563 for its jet ski"
}
```
