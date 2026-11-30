---
ns: HUD
aliases: ["_SET_MISSION_HUD_FLASHING"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_STRIKE_THROUGH

```c
// 0xFFA7F63EF8C094CD
void _SET_MISSION_HUD_ITEM_STRIKE_THROUGH(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD7D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_STRIKE_THROUGH",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> 1444cf400 -> 1423961d0 mission HUD model byte +0x189 (binding +0x20); scripts clear it beside 0xE7D9(0) in HUD teardown. Meaning guessed; name keeps order before _SET_MISSION_HUD_ITEM_TEXT_STRING."
}
```
