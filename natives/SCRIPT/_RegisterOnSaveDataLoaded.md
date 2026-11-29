---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _REGISTER_ON_SAVE_DATA_LOADED

```c
// 0x06553FFF8EA70F66
void _REGISTER_ON_SAVE_DATA_LOADED(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450B2E0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_ON_SAVE_DATA_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate, category) -> FUN_145867070: for the current script (TLS+0x1478, owner +0x348) stores {category & 0xffffff07 or 0x10, owner, delegate} into list DAT_147bc4788 or DAT_147bc4798; gamemodes calls it right after _REGISTER_SAVE_DATA_CALLBACKS (0x10440F8E) with the same category (7, 11, 12), and the callback marks its owner ready and runs a continuation; no bracket (the 0x450ac"
}
```
