---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _MARK_GAME_MODE_FOR_EXIT

```c
// 0x669E392E14195EE9
void _MARK_GAME_MODE_FOR_EXIT();
```

## Research
```json
{
 "rva": "0x03C0F620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "posts mode event 8 (default mode) or 6 and sets +0x1a4, refreshes +0x1b2 via 142931d00, then sets game mode state +0x74 = 3 keeping the previous in +0x70 | third blind reading agrees: _MARK_GAME_MODE_READY"
}
```
