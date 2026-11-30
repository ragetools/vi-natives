---
ns: PED
aliases: ["_GET_PED_TRAUMA_HEALTH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_TOTAL_ARMOUR

```c
// 0x6FC6758E4241EB7C
float _GET_PED_TOTAL_ARMOUR(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDA20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_140fe08b0(ped,&cur,&max,6) sums current values of the six slot pools (+0x188+i*0x18, each present only with a pointer) of the health component; scripts test > 0 next to worn-item tag checks. Armour is a guess. | third blind reading agrees: _GET_PED_TOTAL_ARMOUR",
 "scripthook_vi_guess": "GET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
