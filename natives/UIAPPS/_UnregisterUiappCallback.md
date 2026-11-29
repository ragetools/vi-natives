---
ns: UIAPPS
confidence: rage.tools estimate low
---
## _UNREGISTER_UIAPP_CALLBACK

```c
// 0xEA985A67AAF84F7A
void _UNREGISTER_UIAPP_CALLBACK(unsigned int p0, Any p1);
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
 "estimate_evidence": "confidence:low: (appHash, delegate unused): FUN_14591e9b0 -> FUN_141c334b0 erases the hash's entry from registry DAT_149e249a8 (the one 0x6798 fills); second argument unused by the handler; called on teardown with photomode 0xE1B6886F, 0x6BAD79F2 (48 calls), 0x26B62001"
}
```
