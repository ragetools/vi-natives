---
ns: UIAPPS
confidence: rage.tools estimate low
---
## _REGISTER_UIAPP_CALLBACK

```c
// 0x6798EC4CB000A1CB
void _REGISTER_UIAPP_CALLBACK(unsigned int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CCF90",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UIAPPS::_REGISTER_UIAPP_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (appHash, System.Delegate): FUN_145beffc0 -> FUN_141deaa80 inserts into the hash-keyed registry DAT_149e249a8 (0xD0-byte buckets); hashes are UI app names: joaat photomode=0xE1B6886F, progress_menu=0x14B6FFAA, plus credits; second arg always a new System.Delegate; 0xEA98 removes"
}
```
