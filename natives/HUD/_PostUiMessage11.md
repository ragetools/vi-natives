---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_11

```c
// 0xBA7724030088670D
unsigned int _POST_UI_MESSAGE_11(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_11",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script-object argument (style hash 0xBC0DEBB4, localized text, ints); FUN_145a50840 -> FUN_141cf06d0(0xB, obj) posted as type 11; scripts poll _GET_MESSAGE_REQUEST_STATUS(11, id)"
}
```
