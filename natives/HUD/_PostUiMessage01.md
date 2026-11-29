---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_01

```c
// 0xE03ED5F3CF89BE78
unsigned int _POST_UI_MESSAGE_01(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_01",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f2790 -> FUN_1444f2800: 0x70-byte message (FUN_1423c1000), +0x48 = 1, posted as type 1 by FUN_141ca1cd0; scripts fill style 0xCFDA72CC, two localized texts and a float; same family as 0x9E6D (type 2)"
}
```
