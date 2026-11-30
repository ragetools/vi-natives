---
ns: ITEMSETS
aliases: ["_QUERY_DATA_ITEM_DISCOVERABLE_KEYS"]
confidence: rage.tools estimate low
---
## _QUERY_ITEMSET_FROM_ITEM

```c
// 0xB330F335BBABBCF7
Any _QUERY_ITEMSET_FROM_ITEM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045045D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMSETS::_QUERY_ITEMSET_FROM_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the record by hash (FUN_1401a3430, the map 0xD4CB reads) and returns a new script array built from it, or an empty one; story000 iterates the returned array per item."
}
```
