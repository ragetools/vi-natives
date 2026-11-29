---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_QUERY_ITEMS

```c
// 0xEEE1A7927BDBDDFD
Any _INVENTORY_QUERY_ITEMS(int p0, Any* p1, BOOL p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E8AF20",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_QUERY_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, i64, bool, bool, i64, int) -> i64: 143ea6750 large builder (14192d3c0, 143e9a570, 141b16390, 143ea6d80, 0x1000000 size guard, 142edec80) returning a handle; one call with literals 1 and 31552; purpose not settled"
}
```
