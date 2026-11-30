---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _FORCE_SET_PED_ARMOUR_ON_BODY_PART

```c
// 0xD4074D363491668F
void _FORCE_SET_PED_ARMOUR_ON_BODY_PART(Ped p0, float armour, int bodyPart, BOOL applyDamage);
```

## Parameters
* **p0**:
* **armour**:
* **bodyPart**:
* **applyDamage**:

## Research
```json
{
 "rva": "0x04BCA200",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "body-part armour record (shared with _GET_PED_ARMOUR_ON_BODY_PART) updated in damage comp 0x15 +0x188+part*0x18, or with bool and value<=0 applies damage (APPLY_DAMAGE_TO_PED path); script writes back reduced _GET_PED_ARMOUR_ON_BODY_PART",
 "estimate": "PED::_FORCE_SET_PED_ARMOUR_ON_BODY_PART",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, value, part, bool): FUN_142b84b60(ped, part) armour record (float +0, item +0x10); FUN_142b84ba0 stores the value, or with the bool and value<=0 FUN_142b836f0 removes the item; script reads 0x8A0D, subtracts damage, writes back; name forced into FORCE_PED_TO_OPEN_PARACHUTE..0x6938, the verb is the weak part"
}
```
