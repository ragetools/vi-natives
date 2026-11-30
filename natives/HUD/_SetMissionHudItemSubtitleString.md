---
ns: HUD
aliases: ["_SET_MISSION_HUD_ITEM_VALUE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_ITEM_SUBTITLE_STRING

```c
// 0x85F3D981AA4FEC6E
void _SET_MISSION_HUD_ITEM_SUBTITLE_STRING(Any text);
```

## Parameters
* **text**:

## Research
```json
{
 "rva": "0x044CD870",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "UI cached-objective/mission HUD item object (guard bytes +0x1bc==1,+0x1b8==0); stores 8-byte pointer at +0x140 (called with 0 next to ITEM_TEXT_STRING). | third blind reading agrees: _SET_MISSION_HUD_ITEM_SUBTEXT_STRING"
}
```
