---
ns: PLAYER
aliases: ["_NOTIFY_LAW_REPORTS_PLAYER_ARRESTED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _NOTIFY_PLAYER_ARRESTED

```c
// 0x37C2A57BF1776B43
void _NOTIFY_PLAYER_ARRESTED();
```

## Research
```json
{
 "rva": "0x04BF6E10",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No args; called right after _SET_PLAYER_STATE_ARRESTED and before _CAPTURE_PLAYER_POSITION; sets a 15000 timer and fades via a lock-protected helper. | third blind reading agrees: _NOTIFY_PLAYER_ARRESTED"
}
```
