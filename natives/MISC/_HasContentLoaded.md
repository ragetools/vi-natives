---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_CONTENT_LOADED

```c
// 0xDC063390A9407E47
BOOL _HAS_CONTENT_LOADED();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3720",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Returns byte +0x61 of manager DAT_1492e0448; gamemodes.story000 returns -2 (not ready) while it is false, right after checking the player character hash. Word guessed. | third blind reading agrees: _HAS_CONTENT_DATA_LOADED"
}
```
