---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TELEMETRY_SET_GAME_MODE

```c
// 0x823DB679CC044A99
void _TELEMETRY_SET_GAME_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CAF20",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> 141c2f310 -> 14263c9f0 on the telemetry session DAT_149e24d98+0x128; the one script passes the result of _GET_CURRENT_GAME_MODE_HASH; sorts after 0x8AD8 and before 0xF307 (same session) and TELEMETRY_SHOP_ENTRY"
}
```
