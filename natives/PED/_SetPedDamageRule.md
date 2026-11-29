---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_DAMAGE_RULE

```c
// 0xAFD758C5B0C02604
void _SET_PED_DAMAGE_RULE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD87B0",
 "calls": 63,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,hash): damage-modifier component (FUN_144eda820->FUN_14578f8a0) +0x1cc = hash; literals hitbodytrunk_oneshotkill 0x3563AEB8, hitbodytrunk_oneshotkillincludingarmor, movingtarget_targetdamagereduction, and 0 to clear; after 0xC1AD, before 0x762C and APPLY_DAMAGE_TO_PED; the noun is a guess"
}
```
