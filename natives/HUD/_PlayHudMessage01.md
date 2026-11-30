---
ns: HUD
aliases: ["_POST_UI_MESSAGE_01"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_01

```c
// 0xE03ED5F3CF89BE78
Hash _PLAY_HUD_MESSAGE_01(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1730",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_01",
 "estimate_confidence": "low",
 "estimate_evidence": "0x70-byte message posted as type 1 on the UI manager, returns request id; scripts fill style 0xCFDA72CC, two _CREATE_LOCALIZED_TEXT objects and a duration in seconds"
}
```
