---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_OVERRIDE_PED_DAMAGE_PACKS

```c
// 0x2BDC2796D016ECAD
void _SET_OVERRIDE_PED_DAMAGE_PACKS(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD76D0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,bool): FUN_144be26e0 clears bit 4 of +0x1408 in the same damage component as 0xCB20 when true, sets it when false; scripts call 1 right after three APPLY_PED_DAMAGE_PACK and 0 after _CLEAR_PED_SPECIFIC_DAMAGE_PACK. | blind second reading: _SET_PED_ACCEPTS_DAMAGE_PACKS"
}
```
