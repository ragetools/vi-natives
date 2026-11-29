---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_SEARCH_CANCEL

```c
// 0x865ECCD833FB256E
void _NETWORK_SPAWN_SEARCH_CANCEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15C90",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(search id) -> 143245640: find the search (1432454c0), if running (143242cc0) stop it (143242820), assert 0x46c05f75 otherwise; scripts call it on cancellation and after state 4 when 0x528F says it is still active"
}
```
