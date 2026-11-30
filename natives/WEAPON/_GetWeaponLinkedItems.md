---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WEAPON_LINKED_ITEMS

```c
// 0x5908565E92A7BEBF
void _GET_WEAPON_LINKED_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A87B20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WEAPON::_GET_WEAPON_LINKED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "144aa9b00: item table DAT_14aae38b8 lookup by hash, item +0x19==1, copies list +0x34 count/+0x38 entries' +0x20 hashes into the script array; shared.cs reads the length; what the list means is a guess"
}
```
