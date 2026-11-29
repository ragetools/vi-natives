---
ns: MOBILE
confidence: rage.tools estimate low
---
## _CAN_PED_USE_PHONE_WHILE_HOLDING_ITEM

```c
// 0x6B3565F08B6C6D72
BOOL _CAN_PED_USE_PHONE_WHILE_HOLDING_ITEM(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C12720",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_CAN_PED_USE_PHONE_WHILE_HOLDING_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 1424bc820: 144fc52b0(ped,0), not +0xb1 bit 2, then the item-interaction task (144f3e9a0) +0x550 judged by 1408a62e0/140704870; true when none blocks; gamemodes pairs it with 0x954E; phone helper family; noun a guess"
}
```
