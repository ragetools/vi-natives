---
ns: ITEMDATABASE
aliases: ["_SET_ENABLED_BLIP_STYLES"]
confidence: rage.tools estimate low
---
## _SET_ENTITLED_ITEM_HASHES

```c
// 0x85DB40816CF87C8E
void _SET_ENTITLED_ITEM_HASHES(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2F00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ITEMDATABASE::_SET_ENTITLED_ITEM_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "Resets UI manager 149e24e00, clears +0x37c and applies the +0xc80 table lookup callback to each hash of a HashString[]; mode 0 (array form) of the shared.cs switch with 0x8171/0xD06D"
}
```
