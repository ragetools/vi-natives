---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_COMMIT_CHILD_QUERY

```c
// 0x0F6ED769F4BE5742
int _INVENTORY_COMMIT_CHILD_QUERY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E896A0",
 "calls": 47,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_COMMIT_CHILD_QUERY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (queryIndex) -> int: slot table 0x1498f7370 (15 entries, 1419111b0 < 0xf, shared with 0x3F09 state / 0x9BD7 destroy / 0xDBEA params); if object +0x16c > 0 calls 140daaba0 (returns object +8 id, default DAT_14ab3cd80) else deletes it; frees the slot; scripts call it only after 0x3F09 returns 0; sits between the INVENTORY_ADD_ITEM_WITH_GUID-shaped 0xF1FD (7 cells) and INVENTORY_COMPA"
}
```
