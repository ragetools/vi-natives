---
ns: PED
aliases: ["VI_SET_PED_VITAL"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_ARMOUR_ZONE_HEALTH

```c
// 0xC3357AF4A6E5DEC9
void _SET_PED_ARMOUR_ZONE_HEALTH(Ped p0, float value, int index);
```

## Parameters
* **p0**:
* **value**:
* **index**:

## Research
```json
{
 "rva": "0x04BD79E0",
 "calls": 79,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,float,index): FUN_144be2480 clamps the value against the per-index record (indices 0..5) of the incapacitation component, or applies damage when it falls to 0; scripts refill every index 0..5 with its max right after SET_PED_ALERTNESS(armour hash). Shares callees with SET_PED_ALERTNESS. | blind second reading: _SET_PED_ARMOR_ZONE_HEALTH",
 "scripthook_vi_guess": "VI_SET_PED_VITAL",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
