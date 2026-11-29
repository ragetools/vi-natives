---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_INVENTORY_GUID_FROM_KEY

```c
// 0x2C6B60F41C27E554
Entity _GET_INVENTORY_GUID_FROM_KEY(int p0);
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
 "estimate": "ITEMDATABASE::_GET_INVENTORY_GUID_FROM_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> guid: hash map DAT_14a922c18/c20 lookup by the int, returns a 16-byte guid; callers compare it with Guid.Empty and pass it to item-list methods; lock-free handler; bracket GET_..GET_IS_BOAT_CAPSIZED"
}
```
