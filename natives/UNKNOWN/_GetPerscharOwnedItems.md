---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_OWNED_ITEMS

```c
// 0xB2D3D1F420EDAE03
Any _GET_PERSCHAR_OWNED_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445E730",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_PERSCHAR_OWNED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> script u32 array via service 0xfb9e... and 142b21ab0 under lock 147bd56a0 (estate registry); scripts test it for 0x23901020/0xE8E19F36 and match its entries with ITEMDATABASE acquire-cost items; nouns guessed"
}
```
