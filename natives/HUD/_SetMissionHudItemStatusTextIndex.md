---
ns: HUD
aliases: ["_SET_MISSION_HUD_STYLE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_STATUS_TEXT_INDEX

```c
// 0xF9C7B0603C5413B9
void _SET_MISSION_HUD_ITEM_STATUS_TEXT_INDEX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD780",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_STATUS_TEXT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "(int) -> 1444cf420 -> 142396250 mission HUD model int +0x160 (binding +0x10); one site passes f_68 + 650 when that field changes. Meaning guessed."
}
```
