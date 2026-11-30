---
ns: UIAPPS
aliases: ["_UNREGISTER_UIAPP_CALLBACKS"]
confidence: rage.tools estimate low
---
## _UNREGISTER_UIAPP_HANDLERS

```c
// 0x373CB2F4F4390173
void _UNREGISTER_UIAPP_HANDLERS(Hash p0);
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
 "estimate": "UIAPPS::_UNREGISTER_UIAPP_HANDLERS",
 "estimate_confidence": "low",
 "estimate_evidence": "Same erase of the hash entry from UI-app registry 0x149e249a8 as 0xEA98 but without a delegate; scripts call it with Hash(arcade_game) on cleanup, and right before re-registering with 0x6798EC4CB000A1CB."
}
```
