---
ns: HUD
aliases: ["_POST_UI_MESSAGE_04"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_04

```c
// 0x808D0C83BECE7ACE
Hash _PLAY_HUD_MESSAGE_04(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1970",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_04",
 "estimate_confidence": "low",
 "estimate_evidence": "0x68-byte message (FUN_145ca74d0), +0x48 = 4, posted as type 4, returns request id; shared fills style 0xEDE11BCF and a duration in seconds (ms/1000)"
}
```
