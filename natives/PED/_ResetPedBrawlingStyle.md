---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _RESET_PED_BRAWLING_STYLE

```c
// 0x1634B203627201D2
void _RESET_PED_BRAWLING_STYLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4CE0",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "ped -> FUN_144be44a0: component FUN_144eda700, FUN_140d5d560 then FUN_140a7c530(comp, 6, 0) clears dirty slot 6 at +0x10dac; _SET_PED_BRAWLING_STYLE (FUN_1458a90c0) sets the same slot 6 to 1 after FUN_140d5d640; the name rests on the setter's listing name"
}
```
