---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_ARRAY_ELEMENT_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_LIST_ITEM

```c
// 0xA74F3E653F07CF97
int _TAG_GET_LIST_ITEM(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466B70",
 "calls": 531,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144475720 -> 142a1d1c0: record = 1417b9080(list hash); returns *(u32*)(record+0x10 + 4*index) when 0 <= index < record+0xc, else 0; scripts feed it to 0x35AC71F2B30D834B / 0x50B831D1E99F53A5",
 "scripthook_vi_guess": "VI_GET_SCRIPT_ARRAY_ELEMENT_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
