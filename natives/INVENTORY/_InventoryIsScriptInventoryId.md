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
 "estimate_evidence": "confidence:low: (id) -> bool: (id & 0xff000000) is 0xC0000000 or 0xD0000000 (FUN_1420a0ce0); scripts gate UNLOCK_IS_UNLOCKED(0x35FBEA7B) and 0xA690DB2A8556E584 on it with ids from type_038FA463B2307109.Method_79; the class meaning is still a guess; unchanged"
}
```
