---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_DAMAGE_MODIFIER_PROFILE

```c
// 0x84A34B66F4F04D1E
void _SET_PED_DAMAGE_MODIFIER_PROFILE(Ped p0, Hash profile);
```

## Parameters
* **p0**:
* **profile**:

## Research
```json
{
 "rva": "0x04BDD3E0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_144bdd610: ped damage-modifier record (shared by 27 damage natives) +0x44 = hash; scripts pass 0x2971702F/0x432559EC when enabling and 0 on cleanup beside 0x88C1; sorts after _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER | third blind reading agrees: _SET_PED_DAMAGE_PROFILE_OVERRIDE"
}
```
