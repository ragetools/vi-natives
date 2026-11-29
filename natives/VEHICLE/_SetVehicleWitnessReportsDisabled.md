---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_WITNESS_REPORTS_DISABLED

```c
// 0x653CCE72EB25BF95
void _SET_VEHICLE_WITNESS_REPORTS_DISABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95070",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_WITNESS_REPORTS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9b520: vehicle component 0x2e (14502b780) +0x254 bit 16 = bool (sibling bits 5 = 0xE58D, 7 = 0x7B82); callers beside SET_ENTITY_PROOFS, REMOVE_SHOCKING_EVENT, SET_PED_CONFIG_FLAG; bracket SET_VEHICLE_WILL_TELL_OTHERS_TO_HURRY..SET_VOLUME_COORDS; words guessed"
}
```
