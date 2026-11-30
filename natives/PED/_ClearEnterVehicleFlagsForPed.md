---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED

```c
// 0x25AB50A437E9F166
void _CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7990",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_ENTER_VEHICLE_FLAGS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): same component as 0x0CB0, zeroes the bitset at +0x2F0 that a sibling sets flag by flag; scripts call it beside AITRANSPORT._CLEAR_ALL_SEAT_PREFERENCE_SLOTS and move-blend clears"
}
```
