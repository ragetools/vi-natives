---
ns: VEHICLE
aliases: ["_UNLOCK_VEHICLE"]
confidence: rage.tools estimate low
---
## _UNASSIGN_ALL_VEHICLE_SLOTS

```c
// 0x658EC017F69F28BD
void _UNASSIGN_ALL_VEHICLE_SLOTS(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A96A80",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_UNASSIGN_ALL_VEHICLE_SLOTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Zeroes all 16 bytes at +0x230 of the vehicle AI component (144db7a10), the same four int slots 0x3662 clears one at a time; scripts call it on the old vehicle before taking a new one."
}
```
