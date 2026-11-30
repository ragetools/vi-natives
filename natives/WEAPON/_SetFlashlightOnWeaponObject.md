---
ns: WEAPON
confidence: rage.tools exe-ghidra
---
## _SET_FLASHLIGHT_ON_WEAPON_OBJECT

```c
// 0xF293FF178DF6CD4B
void _SET_FLASHLIGHT_ON_WEAPON_OBJECT(Object weaponObject, BOOL toggle);
```

## Parameters
* **weaponObject**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8F6D0",
 "calls": 38,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(object,bool): weapon component of the object, extension 0x0A370096, bit 0 of +0x2c = bool (bit 6 marks a change); scripts pass GET_CURRENT_PED_WEAPON_ENTITY_INDEX and switch it off after _IS_FLASHLIGHT_ON_WEAPON_OBJECT is true.",
 "estimate": "WEAPON::_SET_FLASHLIGHT_ON_WEAPON_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, bool) -> CObject (14133bbd0), extension 0x0A370096 in the comp 0x8001d +0x1f08 list, 1400b1030 sets bit0 of +0x2c; fed GET_CURRENT_PED_WEAPON_ENTITY_INDEX or the object at each GET_PED_WEAPON_GUID_AT_ATTACH_POINT; flashlight is a guess from the weapon-object context, sorts before SET_FORCE_HD_VEHICLE"
}
```
