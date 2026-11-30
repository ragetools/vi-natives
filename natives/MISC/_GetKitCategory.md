---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_KIT_CATEGORY

```c
// 0xDD880D8F2B9452E2
int _GET_KIT_CATEGORY(Hash kit);
```

## Parameters
* **kit**:

## Return value

## Research
```json
{
 "rva": "0x03E862D0",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hash -> kit record (140065fb0, db 0) field +0x18, 0 when absent; field meaning unknown. | third blind reading agrees: _GET_KIT_CATEGORY"
}
```
