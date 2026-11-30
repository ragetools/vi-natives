---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ALLOW_WEAPON_FOR_PED

```c
// 0x230E8BDB5C8E9588
void _SET_ALLOW_WEAPON_FOR_PED(Ped p0, Hash weaponHash, BOOL allow);
```

## Parameters
* **p0**:
* **weaponHash**:
* **allow**:

## Research
```json
{
 "rva": "0x04A8E050",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, weapon hash, bool) get-or-adds ped weapon component 0x2004b (14166aa10, shared with SET_ALLOW_ANY_WEAPON_DROP): bool 0 adds the hash to the set +0x1458/+0x1460, 1 removes it; one call on a cop ped | blind second reading: _SET_ALLOW_WEAPON_TYPE_FOR_PED"
}
```
