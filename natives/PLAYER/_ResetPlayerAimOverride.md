---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_PLAYER_AIM_OVERRIDE

```c
// 0x05A8BB5E53B65B80
void _RESET_PLAYER_AIM_OVERRIDE(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x04505B20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): writes -1.0 (no override) to +0x146C of the player-info +0x10C8 object; siblings 0xEE16/0xE5D6 reset +0x1464/+0x1468/+0x1460; called in mission cleanup beside SET_PED_CONFIG_FLAG resets; field meaning guessed | third blind reading agrees: _RESET_PLAYER_ABILITY_OVERRIDE"
}
```
