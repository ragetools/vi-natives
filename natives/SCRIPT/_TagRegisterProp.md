---
ns: SCRIPT
aliases: ["VI_SET_SCRIPT_PROP_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REGISTER_PROP

```c
// 0x81A8462CE17BB2C0
BOOL _TAG_REGISTER_PROP(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044680A0",
 "calls": 157,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, entity) -> bool: 144470c10 -> 142a0eb80, which passes record type 0x8DA61C38 = joaat(\"prop\") to 142a0e070; shipped _TAG_REGISTER_PED's core 142a0eb50 passes 0x34D90761 = joaat(\"ped\") to the same 142a0e070; sorts between _TAG_REGISTER_PED and _TAG_REGISTER_VEHICLE as its handler does",
 "scripthook_vi_guess": "VI_SET_SCRIPT_PROP_BY_NAME",
 "scripthook_vi_confidence": "inferred-high"
}
```
