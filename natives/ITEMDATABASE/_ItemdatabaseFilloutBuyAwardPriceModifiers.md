---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_FILLOUT_BUY_AWARD_INFO"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_FILLOUT_BUY_AWARD_PRICE_MODIFIERS

```c
// 0x3ACEE1955E2D7A53
BOOL _ITEMDATABASE_FILLOUT_BUY_AWARD_PRICE_MODIFIERS(Hash buyAward, Any* outModifiers, int p2);
```

## Parameters
* **buyAward**:
* **outModifiers**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8CD30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Looks up the buyable award (same lookup as ITEMDATABASE_IS_BUYABLE_AWARD_VALID, DB 14abb75a0) and writes its hash list with the price-modifier array writer (as _GET_ITEM_PRICE_MODIFIERS); script calls it right after IS_BUYABLE_AWARD_VALID.",
 "estimate": "ITEMDATABASE::_ITEMDATABASE_FILLOUT_BUY_AWARD_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (award, &struct, 0); script calls it only after ITEMDATABASE_IS_BUYABLE_AWARD_VALID succeeds; callee unreadable (Ghidra I/O error); sits between _FILLOUT_BUY_AWARD_ACQUIRE_COSTS and _FILLOUT_BUY_AWARD_UI_DATA"
}
```
