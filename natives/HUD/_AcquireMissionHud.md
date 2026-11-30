---
ns: HUD
aliases: ["_DATABINDING_ACTIVATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ACQUIRE_MISSION_HUD

```c
// 0x97EEEEFD6783B02A
BOOL _ACQUIRE_MISSION_HUD();
```

## Return value

## Research
```json
{
 "rva": "0x044BBCB0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "one-time init of the mission HUD object DAT_149e24de0 (resets its ~37 fields incl. the _SET_MISSION_HUD_LIST_VISIBLE byte), registers it with data binding (helper of _DATABINDING_REGISTER_OBJECT), returns true when it ran; first call in UI screen constructors | third blind reading agrees: _ACQUIRE_MISSION_HUD"
}
```
