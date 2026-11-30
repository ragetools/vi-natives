---
ns: ITEMDATABASE
aliases: ["_GET_INVENTORY_GUID_FROM_KEY"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_GUID_FROM_KEY

```c
// 0x2C6B60F41C27E554
Entity _GET_INSTANCE_GUID_FROM_KEY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83450",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_GUID_FROM_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: looks the int up in hash map 14a922c18/c20 and returns a 16-byte guid. Callers compare it with Guid.Empty and pass it to item-list methods."
}
```
