---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_08

```c
// 0x980649006A81A193
unsigned int _POST_UI_MESSAGE_08(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_08",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: script-object argument; FUN_1444f23e0 -> FUN_1444f2450: 0x88-byte message (FUN_1423c0cb0) posted as type 8 to DAT_149e249b0, returns the request id"
}
```
