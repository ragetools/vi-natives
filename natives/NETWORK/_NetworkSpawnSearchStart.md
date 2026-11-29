---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_SEARCH_START

```c
// 0x72C7F66A4407ABB9
int _NETWORK_SPAWN_SEARCH_START(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C15E50",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(random seed) -> 143245860 on the spawn manager returns the new search id (stored in f_28) that every other SPAWN_SEARCH native takes; called right after the config is built, with System.Random.Next"
}
```
