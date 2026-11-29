---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_INVENTORY_ID_QUERY_STATE

```c
// 0x370F26D5ED02CF31
int _INVENTORY_GET_INVENTORY_ID_QUERY_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8A390",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_INVENTORY_ID_QUERY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, queryId) -> int: inventory 140b44d50, 140c38210 locks inventory+0x20 and returns +0xec of entry id in table inventory+0x10 (0 if absent); scripts compare with 5 before 0xB162 reads results; the name is forced between ..._ID_FROM_VEHICLE and 0x966C and is a guess"
}
```
