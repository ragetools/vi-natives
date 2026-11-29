---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_ALL_PED_TARGETS

```c
// 0xBE805B0AA4322FE8
void _CLEAR_ALL_PED_TARGETS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7760",
 "calls": 90,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_ALL_PED_TARGETS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> FUN_145bc35d0/0x145bc3640: collects up to 32 ids from the ped (FUN_14112c880), removes each (FUN_141bee840) whose definition in DAT_14a9e8908+0x500 lacks flag 1; called in ped cleanups before AITRANSPORT._CLEAR_ALL_SEAT_PREFERENCE_SLOTS; bracket after CHANGE_PED_STAMINA, before 0xAB23; noun from the earlier estimate"
}
```
