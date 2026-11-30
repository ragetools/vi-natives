---
ns: HUD
aliases: ["_SET_MISSION_HUD_TIMER_PAUSED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_ALERT_ACTIVE

```c
// 0xB819FB65FCC30E80
void _SET_MISSION_HUD_ALERT_ACTIVE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x044CD820",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a0 and posts a UI change; scripts mirror struct flag f_6C, set 0 then 1 to retrigger it and set 1 with mode flags f_6E/f_6F; exact element guessed | third blind reading agrees: _SET_MISSION_HUD_ITEM_ACTIVE"
}
```
