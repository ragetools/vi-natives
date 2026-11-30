---
ns: HUD
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_NOTIFICATION_VISIBLE

```c
// 0x63DCA37ACEEB4F2E
void _SET_MISSION_HUD_NOTIFICATION_VISIBLE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x044CDBA0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a5; scripts mirror it in HUD object f_108 and clear it on teardown; element guessed | third blind reading agrees: _SET_MISSION_HUD_NOTIFICATION_VISIBLE"
}
```
