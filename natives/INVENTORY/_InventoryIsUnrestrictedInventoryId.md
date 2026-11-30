---
ns: INVENTORY
aliases: ["_INVENTORY_QUERY_IS_NOT_LOCAL_ID"]
confidence: rage.tools estimate low
---
## _INVENTORY_IS_UNRESTRICTED_INVENTORY_ID

```c
// 0xDFD713058BEEB473
BOOL _INVENTORY_IS_UNRESTRICTED_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8ACF0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_UNRESTRICTED_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventoryId) -> !140b7cb40: false only when the id carries tag 0xD0000000 (high byte) and 140b7cb70 holds; shared.cs picks it outside the tutorial session (0xB565 inside) and gates on it; noun 'remote' is a guess"
}
```
