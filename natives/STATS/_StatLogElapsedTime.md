---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STAT_LOG_ELAPSED_TIME

```c
// 0x6A74796B707524B6
void _STAT_LOG_ELAPSED_TIME(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464170",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(key) -> 143332b50 posts message 0xe5; its listener 1433173f0 (registered by FUN_1457388a0) stores stat(0xD5A6FB7A,key) minus the 0x023176B4 baseline into stat 0x2F267FD9[key] and sets 0xBAF4B822[key]=1; script key 0x9858A1A4"
}
```
