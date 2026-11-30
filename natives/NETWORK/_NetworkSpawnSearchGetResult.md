---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_SEARCH_GET_RESULT

```c
// 0xFCD1F30D09AB4611
void _NETWORK_SPAWN_SEARCH_GET_RESULT(int p0, int p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C15D40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(search id, index, out struct) -> 143245760 result entry; position copied and, when the search's config has a vehicle (+0x27950), transformed into that vehicle's space; the caller reads a vector and a float per result"
}
```
