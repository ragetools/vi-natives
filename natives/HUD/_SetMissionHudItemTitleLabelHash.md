---
ns: HUD
aliases: ["_SET_MISSION_HUD_ITEM_ICON"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_ITEM_TITLE_LABEL_HASH

```c
// 0xF485F847455766CC
void _SET_MISSION_HUD_ITEM_TITLE_LABEL_HASH(Hash labelHash);
```

## Parameters
* **labelHash**:

## Research
```json
{
 "rva": "0x044CD9C0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "UI cached-objective/mission HUD item object (guard bytes +0x1bc==1,+0x1b8==0); sets int +0x148; callers pass literal label hashes right after ITEM_TEXT_STRING. | third blind reading agrees: _SET_MISSION_HUD_ITEM_TITLE_HASH"
}
```
