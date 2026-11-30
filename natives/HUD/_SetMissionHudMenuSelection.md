---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_MENU_SELECTION

```c
// 0x5759F88045FD963B
void _SET_MISSION_HUD_MENU_SELECTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDB50",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_MENU_SELECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "stores an int in a separate UI model (via SharedBy16 accessor) and posts change hash 0x18872d8f through DAT_149e24da8; scripts pass an index read from a menu object, then call 0xBAD6/0x21A8"
}
```
