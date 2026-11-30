---
ns: HUD
aliases: ["_UNHOOK_UI_EVENT_CALLBACK"]
confidence: rage.tools estimate low
---
## _UNHOOK_UI_MESSAGE_CALLBACK

```c
// 0x73B63EE760593425
void _UNHOOK_UI_MESSAGE_CALLBACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB6A0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_UNHOOK_UI_MESSAGE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "1444d2670 -> 14225dc10 on the UI manager (shared with _REGISTER_UI_MESSAGE_CALLBACK) removes the calling thread's callback for the type; scripts pass 4/12 when clearing a stored registration flag"
}
```
