---
ns: ITEMDATABASE
aliases: ["_GET_MODIFIER_LIST"]
confidence: rage.tools estimate low
---
## _GET_MODIFIER_TAGS

```c
// 0x505F442D9B201ACE
BOOL _GET_MODIFIER_TAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84980",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_MODIFIER_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "same table DAT_14a922f40 as 0x8C34ACCDBCC0A7F5, fills the script array from the record's +0x30 list; scripts call it alongside 0x8C34 on vehicle item lists; noun guessed"
}
```
