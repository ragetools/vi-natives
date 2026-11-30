---
ns: HUD
aliases: ["_SET_MISSION_HUD_TRACKER_ACTIVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_ITEM_ENABLED

```c
// 0x9C03F8DA7678F4D7
void _SET_MISSION_HUD_ITEM_ENABLED(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x044CDFC0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "UI cached-objective/mission HUD item object (guard bytes +0x1bc==1,+0x1b8==0); sets bool +0x19c; set 1 on item creation, 0 in reset (mirrors f_B4). | third blind reading agrees: _SET_MISSION_HUD_TIMER_ENABLED"
}
```
