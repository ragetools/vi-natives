---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STAT_ELAPSED_TIME_START

```c
// 0x023176B41DE41F5D
void _STAT_ELAPSED_TIME_START(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463690",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(key) -> 14447cdf0 builds stat id (0xD5A6FB7A, key, 0xD609028B) via 1401807d0 and stores its 64-bit value (143307260, stats store vfunc +0x98) in DAT_149dd7cf8; listener 1433173f0 for message 0xe5 (0x6A74796B) writes stat(0xD5A6FB7A,key) minus this baseline into stat 0x2F267FD9[key] and sets 0xBAF4B822[key]=1; 0xED60569A clears it"
}
```
