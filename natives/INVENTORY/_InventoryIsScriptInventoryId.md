---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_IS_SCRIPT_INVENTORY_ID

```c
// 0xDD3CEDB4D0457EDD
BOOL _INVENTORY_IS_SCRIPT_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8AC90",
 "calls": 106,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_SCRIPT_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "pure id-class test: top byte 0xC0 or 0xD0; scripts gate UNLOCK_IS_UNLOCKED(0x35FBEA7B) on it for ids from Method_79; class meaning guessed"
}
```
