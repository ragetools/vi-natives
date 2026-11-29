---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PLAYER_INTERACTIVE_FOCUS

```c
// 0x39D4C7A1A4BE6172
void _CLEAR_PLAYER_INTERACTIVE_FOCUS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD1D0",
 "calls": 693,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player) -> FUN_14594d740 on the player ped's +0x10C0 component clears slot 9 of 10 (+0x740 + slot*0x120) and restores the default; the focus preset manager is that component's +0x10; scripts call it right before _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET(player, 0)"
}
```
