---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PARTNER_PLAYER_PED

```c
// 0x105DBD64EA6217F7
void _SET_PARTNER_PLAYER_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506FA0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> FUN_144511ab0: player manager (+0x158 object) +0x18 = ped; story000 passes the perschar ped or null at cleanup; follows _SET_PARTNER_PLAYER_CHARACTER_HASH | third blind reading agrees: _SET_PARTNER_PLAYER_PED"
}
```
