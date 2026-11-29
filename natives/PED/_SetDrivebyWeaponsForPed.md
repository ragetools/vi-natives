---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DRIVEBY_WEAPONS_FOR_PED

```c
// 0x6B7AB5B6B0A7B729
void _SET_DRIVEBY_WEAPONS_FOR_PED(Entity p0, unsigned int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8F1C0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DRIVEBY_WEAPONS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, weaponHash, weaponHash) -> ped targeting component slot 0x40 (144ef6280) +0x13c and +0x140; called after _GIVE_WEAPON_COLLECTION_TO_PED with weapon hashes (0x13A8DC79 is compared with GET_CURRENT_PED_WEAPON); bracket SET_DOOR_..SET_DRIVING_ leaves DRIVEBY the natural word; use of the pair unseen"
}
```
