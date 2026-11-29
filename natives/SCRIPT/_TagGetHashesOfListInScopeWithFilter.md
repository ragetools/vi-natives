---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER

```c
// 0xE24247AF5B247C26
Any _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER(unsigned int p0, int p1, Any p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x044667B0",
 "calls": 17,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(list, scope, 4-cell filter) -> 1444764e0 -> 142a1d810 + 1417b90d0 (managed copy of member hashes), returns the array; directly before shipped _TAG_GET_HASHES_OF_LIST_IN_SCOPE (same copy helper), X_WITH_FILTER < X; scripts pass (0xCD9D3DC0, 0x28618C59 shootout, filter) and use [0] with _TAG_GET_VOLUME"
}
```
