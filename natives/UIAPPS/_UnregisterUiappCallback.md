---
ns: UIAPPS
confidence: rage.tools estimate low
---
## _UNREGISTER_UIAPP_CALLBACK

```c
// 0xEA985A67AAF84F7A
void _UNREGISTER_UIAPP_CALLBACK(Hash p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CE510",
 "calls": 66,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UIAPPS::_UNREGISTER_UIAPP_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14591e9b0 erases the app hash's entry from the UI-app callback registry 0x149e249a8 (filled by 0x6798EC4CB000A1CB with (hash, delegate)); delegate argument unused; called on cleanup with Hash(credits)/Hash(photomode) and the stored delegate."
}
```
