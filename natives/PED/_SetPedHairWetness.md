---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_HAIR_WETNESS

```c
// 0x10128FD6A87EE4A5
void _SET_PED_HAIR_WETNESS(Ped p0, float amount);
```

## Parameters
* **p0**:
* **amount**:

## Research
```json
{
 "rva": "0x04BD9040",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,float): FUN_145e8ed30 applies the value through the shader-blend helpers on component FUN_144f12500 (+0x970/+0x974, shared with RESURRECT_PED/APPLY_PED_BLOOD_DAMAGE_BY_ZONE); scripts pair it with SET_PED_SWEAT(1.0) and set 0 beside CLEAR_PED_WETNESS/_CLEAR_PED_SWEAT. Hair noun guessed. | third blind reading agrees: _SET_PED_HAIR_WETNESS"
}
```
