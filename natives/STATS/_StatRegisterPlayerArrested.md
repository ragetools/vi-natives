---
ns: STATS
aliases: ["_STAT_SESSION_RESET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STAT_REGISTER_PLAYER_ARRESTED

```c
// 0x63EE61069DF5807A
void _STAT_REGISTER_PLAYER_ARRESTED();
```

## Research
```json
{
 "rva": "0x04464550",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No-arg stat event called in the arrest branch beside PLAYER._SET_PLAYER_STATE_ARRESTED and _CAPTURE_PLAYER_POSITION. | third blind reading agrees: _STAT_PLAYER_ARRESTED"
}
```
