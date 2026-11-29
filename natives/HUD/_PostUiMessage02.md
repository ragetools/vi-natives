---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_02

```c
// 0x9E6D7DBA958A3325
unsigned int _POST_UI_MESSAGE_02(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_02",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script-object argument (struct: style hash 0x6D399D16, int, _CREATE_LOCALIZED_TEXT object, ints); FUN_1444f2720 -> FUN_141cf06d0(2, obj) builds a 0x68-byte message and posts it to DAT_149e249b0 (FUN_141ca1cd0), returns the request id; type 2; family 0x44c1670..0x44c1d30"
}
```
