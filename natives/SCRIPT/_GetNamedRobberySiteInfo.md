---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_NAMED_ROBBERY_SITE_INFO

```c
// 0x31A680B23ADA811A
BOOL _GET_NAMED_ROBBERY_SITE_INFO(unsigned int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044690F0",
 "calls": 82,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "141c3aa10: same output as 2861 but by site hash in DAT_14ab76980, falling back to the script area by name (144f1f810); scripts read f_1C >= 2"
}
```
