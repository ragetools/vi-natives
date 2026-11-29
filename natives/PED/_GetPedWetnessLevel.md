---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_WETNESS_LEVEL

```c
// 0x0D0B08D30A857C71
float _GET_PED_WETNESS_LEVEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDC20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> wetness component FUN_144e726b0 float +0x3a4; _GET_PED_WETNESS_AMOUNT (just before) returns max(+0x3a0, +0x3ac) of the same component; called next to CLEAR_PED_WETNESS; sorts after GET_PED_WETNESS_AMOUNT, before GET_PEDS_JACKER"
}
```
