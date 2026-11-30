---
ns: MISC
aliases: ["PAUSE_PTFX_THIS_FRAME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _MARK_GAME_MODE_COMPLETE

```c
// 0x46BF42C6424CC83D
void _MARK_GAME_MODE_COMPLETE();
```

## Research
```json
{
 "rva": "0x03C0F5E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "fires callback list 7 (or 9 when the current mode +0x40 is the default 0x31B22B23) of the game mode event table 0x147450f10; pairs with 0x669E which posts 6/8; called from a one-line shared.cs wrapper | third blind reading agrees: _MARK_GAME_MODE_LOADED"
}
```
