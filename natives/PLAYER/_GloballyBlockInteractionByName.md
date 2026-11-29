---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GLOBALLY_BLOCK_INTERACTION_BY_NAME

```c
// 0xBB8CF52675D3F118
void _GLOBALLY_BLOCK_INTERACTION_BY_NAME(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502490",
 "calls": 47,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(name hash): FUN_1436d6610(DAT_14a9b3e18 interaction library, hash) appends the hash to the list +0x1B04/+0x1B08 unless present; the availability check FUN_1436da310 returns blocked reason 0x10E when an interaction's name (+0x24) is in that list; literals are interaction names (0x3770D4D9 is also a child name passed to 0x3F46), called from update functions; verb forced by GET_WANTED_LEVEL_RADIUS <"
}
```
