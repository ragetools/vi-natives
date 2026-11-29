---
ns: UIAPPS
confidence: rage.tools estimate low
---
## _UNREGISTER_UIAPP_CALLBACKS

```c
// 0x373CB2F4F4390173
void _UNREGISTER_UIAPP_CALLBACKS(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE560",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UIAPPS::_UNREGISTER_UIAPP_CALLBACKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (app hash): FUN_14591e9a0 -> FUN_141c334b0 erases the hash's entry from the UI-app registry DAT_149e249a8, the same erase as 0xEA985A67AAF84F7A (wave-3 _UNREGISTER_UIAPP_CALLBACK, delegate argument unused) but with one argument; scripts pass \"arcade_game\" 0x232632EB on teardown and an app id before 0x6798 (register)"
}
```
