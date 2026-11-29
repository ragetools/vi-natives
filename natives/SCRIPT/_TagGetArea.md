---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_AREA_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_AREA

```c
// 0x2C024B662D58A645
int _TAG_GET_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466560",
 "calls": 14511,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(tag) -> int: maps tag to runtime id (+0x13058), returns the second int (+0x18) of the +0x13080 slot whose first int is _TAG_GET_VOLUME's result; new: scripthook-vi reads it as VI_GET_SCRIPT_AREA_BY_NAME, and its result goes to shipped _IS_POINT_IN_SCRIPT_AREA, _GET_SCRIPT_AREA_POSITION and _DELETE_SCRIPT_AREA; AREA rather than SCRIPT_AREA because the name must sort before _TAG_GET_COUNT_OF_PEDS_I",
 "scripthook_vi_guess": "VI_GET_SCRIPT_AREA_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
