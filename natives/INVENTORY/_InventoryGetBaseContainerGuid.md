---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_BASE_CONTAINER_GUID

```c
// 0x1CBF7518D855D957
BOOL _INVENTORY_GET_BASE_CONTAINER_GUID(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E89E30",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_BASE_CONTAINER_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, index <= 12, &guid) -> bool: inventory 140b44d50(id), entry inventory+0x70+index*8, copies its 16-byte guid (+0x20/+0x28) via 141079700; scripts always pass index 4 after _INVENTORY_GET_INVENTORY_ID_FROM_PED; DF7F walks item parents up to the same +0x70 entries; what the 13 slots are is open"
}
```
