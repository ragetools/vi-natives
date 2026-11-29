---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_LOADED_ROBBERY_SITE_INFO

```c
// 0x28615A54F6695440
BOOL _GET_LOADED_ROBBERY_SITE_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04469090",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145e51900: index < DAT_14ab76970 and DAT_14ab767f0[index] -> 141c3aae0 copies it into the script object (type B4F70B97319E61FC, f_18 = site hash); returns bool"
}
```
