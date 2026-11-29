---
ns: PED
confidence: rage.tools estimate low
---
## _FORCE_SET_PED_ARMOUR_ON_BODY_PART

```c
// 0xD4074D363491668F
void _FORCE_SET_PED_ARMOUR_ON_BODY_PART(Entity p0, float p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BCA200",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_FORCE_SET_PED_ARMOUR_ON_BODY_PART",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, value, part, bool): FUN_142b84b60(ped, part) armour record (float +0, item +0x10); FUN_142b84ba0 stores the value, or with the bool and value<=0 FUN_142b836f0 removes the item; script reads 0x8A0D, subtracts damage, writes back; name forced into FORCE_PED_TO_OPEN_PARACHUTE..0x6938, the verb is the weak part"
}
```
