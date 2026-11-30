---
ns: HUD
aliases: ["_POST_UI_MESSAGE_07"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_07

```c
// 0x5E66DD02E54CC35C
Hash _PLAY_HUD_MESSAGE_07(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1AF0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_07",
 "estimate_confidence": "low",
 "estimate_evidence": "0xF8-byte message (FUN_1423c0400) posted as type 7, returns request id; shared clears the previous one with SET_BLIP_PRIORITY(7, id) before posting again"
}
```
