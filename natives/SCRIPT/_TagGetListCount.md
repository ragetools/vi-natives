---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_ARRAY_LENGTH_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_LIST_COUNT

```c
// 0xD7871DF8F0309F1A
int _TAG_GET_LIST_COUNT(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466A60",
 "calls": 471,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144475aa0 -> 142a1d170: record = 1417b9080(list hash); returns record+0xc (member count) or 0; scripts loop i < X(list) calling 0xA74F3E653F07CF97(list, i)",
 "scripthook_vi_guess": "VI_GET_SCRIPT_ARRAY_LENGTH_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
