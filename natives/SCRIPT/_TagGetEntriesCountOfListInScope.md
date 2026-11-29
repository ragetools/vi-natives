---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_ENTRIES_COUNT_OF_LIST_IN_SCOPE

```c
// 0x3BDA92CAF145DB56
int _TAG_GET_ENTRIES_COUNT_OF_LIST_IN_SCOPE(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466680",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(list, scope) -> int: 144476d20 -> 142a1cbc0 -> 142a1cc10(mgr, list, scope) (the list-in-scope finder of _TAG_DISMISS_GROUP) returns its count +0xc; scripts compare it with a counter; vocabulary of shipped _TAG_GET_HASHES_OF_LIST_IN_SCOPE"
}
```
