---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_AWARD_LIST

```c
// 0x47B8464CA68E127D
BOOL _ITEMDATABASE_GET_AWARD_LIST(unsigned int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D1C0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, &array, 0): copies the hash list (+0x58, count +0x60) of a DAT_14abb81f8 record into a script array (141ceb8f0); called with 0xFC62E076, each element then read with 0xCBAA/0x8F4C"
}
```
