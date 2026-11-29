---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_CANCEL_CALLBACK

```c
// 0xC0AA44A215CB8933
void _UNREGISTER_INTERACTION_CANCEL_CALLBACK(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A610",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_CANCEL_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player action, delegate) -> FUN_1419e7150 -> FUN_1419e7180: class 0xD5CBB7E8 object (FUN_1409e4c30), removes the 12-byte delegate entry from list +0x8e0/+0x8e4/+0x8e8; same remover shape as 0x1398 (+0x8b0) and 0x49C4 (+0x838); event word guessed; must sort before 0x4940 and 0x1398"
}
```
