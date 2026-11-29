---
ns: HUD
confidence: rage.tools estimate low
---
## _POST_UI_MESSAGE_00

```c
// 0xC3D88B09FDB62E69
unsigned int _POST_UI_MESSAGE_00(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1670",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_POST_UI_MESSAGE_00",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f2860 -> FUN_1444f28d0: 0xd8-byte message (FUN_1423c1170), +0x48 = 0, posted as type 0 by FUN_141ca1cd0 on the UI manager (FUN_141390610); script struct with style hash 0xB603BEDA; extends wave3's _POST_UI_MESSAGE_NN, whose types ascend with handler address"
}
```
