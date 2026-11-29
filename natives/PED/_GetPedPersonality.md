---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_PED_PERSONALITY

```c
// 0xD7A983AE08CAD2D6
unsigned int _GET_PED_PERSONALITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD540",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> component FUN_140bb8540 +0x15c index into table DAT_1490999a0, entry +4 hash; _SET_PED_PERSONALITY (FUN_145e8ece0 -> FUN_140b4b170) writes the same component index; sorts between GET_PED_PARACHUTE_STATE and GET_PED_QUALITY"
}
```
