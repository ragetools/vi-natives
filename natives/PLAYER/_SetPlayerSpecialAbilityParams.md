---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PLAYER_SPECIAL_ABILITY_PARAMS

```c
// 0xF6D6BFE6D03EA251
void _SET_PLAYER_SPECIAL_ABILITY_PARAMS(Ped p0, int slot, Any* params);
```

## Parameters
* **p0**:
* **slot**:
* **params**:

## Research
```json
{
 "rva": "0x045083B0",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "special-ability slot (+0x70 + slot*8, same array as _SET_PLAYER_SPECIAL_ABILITY_METER) takes a {f0,f4,f8} struct and recomputes meter fields; scripts pass {2.8,0.125,-1} or {-1,0.5,-1} for slot 0 around _CHANGE_PED_SPECIAL_ABILITY_METER | blind second reading: _SET_PLAYER_SPECIAL_ABILITY_RATES"
}
```
