---
ns: HUD
aliases: ["_POST_UI_MESSAGE_08"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_08

```c
// 0x980649006A81A193
Hash _PLAY_HUD_MESSAGE_08(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1BB0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_08",
 "estimate_confidence": "low",
 "estimate_evidence": "0x88-byte message (FUN_1423c0cb0) posted as type 8 on the UI manager, returns request id; scripts fill nested style hashes (e.g. 0xF61F5648)"
}
```
