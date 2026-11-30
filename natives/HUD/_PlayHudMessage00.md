---
ns: HUD
aliases: ["_POST_UI_MESSAGE_00"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_00

```c
// 0xC3D88B09FDB62E69
Hash _PLAY_HUD_MESSAGE_00(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1670",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_00",
 "estimate_confidence": "low",
 "estimate_evidence": "script struct (style 0xB603BEDA, fields) -> 0xd8-byte message posted as type 0 by FUN_141ca1cd0 on the UI manager (shared with _REGISTER_UI_MESSAGE_CALLBACK); returns the request id; family of 10 typed posts"
}
```
