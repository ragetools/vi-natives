---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REMOVE_SCOPE

```c
// 0xEDEF53DAB6ED3CC8
void _TAG_REMOVE_SCOPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044682C0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "144470390->142a17d80: looks up (scope hash, current script) in TAG map +0x130f8 and passes entry+0x18 to the scope teardown 141bf5360(mgr, entry, 0,0,0); 1 arg, void; must sort after TAG_RELEASE and before the request below"
}
```
