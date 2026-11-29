---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SET_ENTRY

```c
// 0xD69755B93B2427DE
BOOL _ITEMDATABASE_GET_ITEM_SET_ENTRY(unsigned int p0, int p1, Any* p2, int p3, int p4, int p5);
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
 "rva": "0x03E8DA70",
 "calls": 35,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SET_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, index, &out, 0, 1, 0) -> bool: 141906b90 on database DAT_14abb9aa8 with a hash map keyed per script thread (144f61e80/144f61f30, +0x248/+0x250); scripts loop it by index until it fails; literal key 0xC791951B; the noun is a guess"
}
```
