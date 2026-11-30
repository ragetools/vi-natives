---
ns: PED
aliases: ["SET_PED_BOUNDS_ORIENTATION"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_BLEEDOUT_TIME

```c
// 0xF7BC525D02CEA2CF
void _SET_PED_BLEEDOUT_TIME(Ped p0, float time);
```

## Parameters
* **p0**:
* **time**:

## Research
```json
{
 "rva": "0x04BD7DE0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,float): FUN_144be1fe0 stores the value at +0x24 of ped component slot 3 (FUN_144e371c0), zeroing the elapsed timer +0x2c when it goes from <=0 to >0; scripts pass 5, 90, 120, 1000. Shares callees with SET_PED_CAN_BE_INCAPACITATED. | blind second reading: _SET_PED_BLEEDOUT_TIME",
 "scripthook_vi_guess": "SET_PED_BOUNDS_ORIENTATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
