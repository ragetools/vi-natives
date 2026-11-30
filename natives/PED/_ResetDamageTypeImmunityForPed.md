---
ns: PED
aliases: ["_RESET_PED_BEHAVIOUR_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_DAMAGE_TYPE_IMMUNITY_FOR_PED

```c
// 0x93FD186DEF384C9D
void _RESET_DAMAGE_TYPE_IMMUNITY_FOR_PED(Ped p0, int damageType);
```

## Parameters
* **p0**:
* **damageType**:

## Research
```json
{
 "rva": "0x04BD4B70",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, i<0x13) -> 144be4500: damage-modifier component (shared with GET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE) clears bit 2 of entry +0xe8+i*0xc; 0xBB571B3FB0D89FC1 (ped,i,bool) sets that bit; scripts pass 2, 9, 10 | blind second reading: _RESET_DAMAGE_TYPE_OVERRIDE_FOR_PED"
}
```
