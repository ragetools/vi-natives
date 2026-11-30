---
ns: INVENTORY
aliases: ["INVENTORY_GET_FREE_SLOT_COUNT"]
confidence: rage.tools estimate low
---
## _INVENTORY_GET_GLOBAL_INVENTORY_ID

```c
// 0x8F1FD60C134D4A0C
int _INVENTORY_GET_GLOBAL_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A1A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_GLOBAL_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "index<5 reads the first int of a 0x88-byte record table at 0x1498f7140, else -1; one call site returns it for p0.f_40 after an != -1 check; noun guessed"
}
```
