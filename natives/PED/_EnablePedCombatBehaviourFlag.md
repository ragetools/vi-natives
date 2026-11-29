---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_PED_COMBAT_BEHAVIOUR_FLAG

```c
// 0xD7E6EB2F7F2ABEB3
void _ENABLE_PED_COMBAT_BEHAVIOUR_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF3850",
 "calls": 202,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_PED_COMBAT_BEHAVIOUR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): 144c0c180 sets or clears bit 4 of +0x4d0 of ped component 0x47; set beside SET_PED_COMBAT_ATTRIBUTES 28/61, cleared while driving; the real bracket is DOES_PLAYER_VEH_HAVE_RADIO..ENABLE_STALL_WARNING_SOUNDS (SET_VEHICLE_CONVERSATIONS_PERSIST at 4bf3700 is out of order), which ENABLE_P fits, but what the bit gates is unknown"
}
```
