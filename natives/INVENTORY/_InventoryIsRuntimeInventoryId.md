---
ns: INVENTORY
aliases: ["_INVENTORY_QUERY_IS_LOCAL_ID"]
confidence: rage.tools estimate low
---
## _INVENTORY_IS_RUNTIME_INVENTORY_ID

```c
// 0xB565F6212F904127
BOOL _INVENTORY_IS_RUNTIME_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8AC30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_RUNTIME_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "true when 140b7cb70 accepts the id (class 0xB0 or managed) and its top byte is 0xD0; 0xDFD7 is its negation outside tutorial sessions; which kind 0xD0 marks is unknown"
}
```
