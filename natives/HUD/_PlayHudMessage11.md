---
ns: HUD
aliases: ["_POST_UI_MESSAGE_11"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_11

```c
// 0xBA7724030088670D
Hash _PLAY_HUD_MESSAGE_11(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1C70",
 "calls": 44,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_11",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141cf06d0(0xB,obj) posts type 11, returns request id; scripts fill style 0xBC0DEBB4, a localized text and a duration, then poll the request status (11, id)"
}
```
