---
ns: MISC
aliases: ["GET_IS_SCRIPTED_TASK_RUNNING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_PLAYER_SETTING_ENABLED_F

```c
// 0x11C1D3EABE30EAC3
BOOL _GET_IS_PLAYER_SETTING_ENABLED_F();
```

## Return value

## Research
```json
{
 "rva": "0x044BEBE0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "No args; returns settings byte +0x376. Gate at the start of two story gamemode handlers. | third blind reading agrees: _GET_IS_SETTING_PLAYER_FEED_ENABLED"
}
```
