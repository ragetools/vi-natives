---
ns: PLAYER
aliases: ["_GET_PLAYER_CURRENT_TARGET_INFO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PLAYER_CURRENT_FOCUS_INFO

```c
// 0xB845C964C7984C2E
BOOL _GET_PLAYER_CURRENT_FOCUS_INFO(Player player, Any* outInfo);
```

## Parameters
* **player**:
* **outInfo**:

## Return value

## Research
```json
{
 "rva": "0x04500B50",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "same FUN_143532c70 target record as 0xC60B but the whole record is copied out (FUN_142cef3a0) into an 8-cell struct; called right before 0xC60B in gamemodes with GET_PLAYER_INDEX | third blind reading agrees: _GET_PLAYER_CURRENT_TARGETING_INFO"
}
```
