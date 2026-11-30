---
ns: SCRIPT
aliases: ["_REGISTER_ON_SAVE_DATA_LOADED"]
confidence: rage.tools estimate low
---
## _REGISTER_SAVE_DATA_LOADED_CALLBACK

```c
// 0x06553FFF8EA70F66
void _REGISTER_SAVE_DATA_LOADED_CALLBACK(Any p0, int p1);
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
 "estimate": "SCRIPT::_REGISTER_SAVE_DATA_LOADED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate, category) stores {category, current script id, delegate} in list 147bc4788 or, for category bit 0x10, 147bc4798; called right after the save-data struct registrations (0x1044/0x4EA8) with the same category 4/7/12"
}
```
