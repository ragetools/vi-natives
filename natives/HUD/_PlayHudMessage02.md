---
ns: HUD
aliases: ["_POST_UI_MESSAGE_02"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_02

```c
// 0x9E6D7DBA958A3325
Hash _PLAY_HUD_MESSAGE_02(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C17F0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_02",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141cf06d0(2,obj) builds a 0x68-byte message posted as type 2, returns request id; scripts fill style 0x6D399D16, one localized text and a 4 s duration"
}
```
