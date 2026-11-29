---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_INTERACTION_OPTION_FLAG

```c
// 0x48226A6B6C29437C
void _ADD_INTERACTION_OPTION_FLAG(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FBF70",
 "calls": 10958,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_INTERACTION_OPTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (child, hash): class 0xD5CBB7E8 child (FUN_1409e4c30), hash validated via FUN_1405049f0 (tables DAT_148efdaf8/DAT_148efdb10) and queued on DAT_14a9b3e18+0x6E00; always applied to the id A484 returns; sorts after the GROUP adders and before A484; noun unconfirmed"
}
```
