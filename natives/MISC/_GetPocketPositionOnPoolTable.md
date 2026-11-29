---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_POCKET_POSITION_ON_POOL_TABLE

```c
// 0xD542F43AAF6245E2
BOOL _GET_POCKET_POSITION_ON_POOL_TABLE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E86E60",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143eb05a0: index > 5 rejected (6 pockets), table from pool manager 0x149dc5d20, 14390a190 writes the position; pool script loops 0..5 and adds 0.5 z; after GET_PED_FROM_INDEXED_ITEM, before GET_PREV_WEATHER_TYPE_HASH_NAME"
}
```
