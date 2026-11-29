---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_07

```c
// 0x5E66DD02E54CC35C
unsigned int _POST_UI_MESSAGE_07(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_07",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script-object argument; FUN_1444f24b0 -> FUN_1444f2520: 0xF8-byte message (FUN_1423c0400) posted as type 7 to DAT_149e249b0, returns the request id"
}
```
