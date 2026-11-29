---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_TARGET_FRAME_RATE

```c
// 0x0BB20F74B5A25613
int _GET_TARGET_FRAME_RATE();
```

## Return value

## Research
```json
{
 "rva": "0x03E87E50",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: 143eaf5d0 returns (int)(1000000.0 / (float)dword 0x1498f84ac), i.e. frames per second from a microseconds-per-frame value; scripts compute 1000/x ms per frame and (1/x)/GET_SYSTEM_TIME_STEP; target vs measured not settled"
}
```
