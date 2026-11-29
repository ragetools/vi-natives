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
 "estimate_evidence": "confidence:low: (item hash, &array) -> 144aa9b00: table DAT_14aae38b8 (the table of 790B and 0xA5B2), record +0x34 count / +0x38 list, each entry's +0x20 hash into the array; the meaning of the list is unknown; before GET_WEAPON_OBJECT_FROM_PED"
}
```
