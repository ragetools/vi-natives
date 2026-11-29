---
ns: PED
aliases: ["SET_ENABLE_PED_ENVEFF_SCALE"]
confidence: rage.tools exe-behaviour+list-medium
---
## SET_ENABLE_SCUBA

```c
// 0x59A52021D56E49E8
void SET_ENABLE_SCUBA(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6B90",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, bool) -> 144be3170: component 144e63d10 +0x238 bit 29 = bool; GTA V SET_ENABLE_SCUBA(Ped, BOOL) sorts just after SET_ENABLE_HANDCUFFS and is untaken; coastguardraid clears it on a ped it detaches and re-physicalises",
 "scripthook_vi_guess": "SET_ENABLE_PED_ENVEFF_SCALE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
