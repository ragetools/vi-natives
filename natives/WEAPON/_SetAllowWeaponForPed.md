---
ns: WEAPON
confidence: rage.tools estimate low
---
## _SET_ALLOW_WEAPON_FOR_PED

```c
// 0x230E8BDB5C8E9588
void _SET_ALLOW_WEAPON_FOR_PED(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8E050",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "WEAPON::_SET_ALLOW_WEAPON_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, weaponHash, bool) -> ped component 0x2004b (14166aa10, get-or-add): bool 0 adds the hash to the hash set +0x1458/+0x1460, bool 1 removes it; 0xEBA4BBDE is a weapon hash (HAS_PED_GOT_WEAPON / GET_CURRENT_PED_WEAPON compare it); one call (ped, 0xEBA4BBDE, 0) in a ped setup; polarity (set = disallowed) inferred"
}
```
