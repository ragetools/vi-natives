---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_04

```c
// 0x808D0C83BECE7ACE
unsigned int _POST_UI_MESSAGE_04(Any* p0);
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
 "estimate": "HUD::_POST_UI_MESSAGE_04",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145a40ef0 -> FUN_141ce8b30: 0x68-byte message (FUN_145ca74d0), +0x48 = 4, posted as type 4 by FUN_141ca1cd0; shared fills style 0xEDE11BCF and a duration in seconds; sits between 0x4D21 and 0x8087 in the type-ordered run"
}
```
