---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_POINTS_CLEAR

```c
// 0xF0DFFDE059C1B0FA
void _NETWORK_SPAWN_POINTS_CLEAR();
```

## Research
```json
{
 "rva": "0x04C15C50",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 143242f90 zeroes spawn config +0x27920, the count of the point list 0xF790 appends to; called with the two config resets before a search; must sort after SPAWN_CONFIG_SET_VEHICLE and before SPAWN_SEARCH_"
}
```
