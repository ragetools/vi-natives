---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_MODIFIER_LIST

```c
// 0x505F442D9B201ACE
BOOL _GET_MODIFIER_LIST(int p0, Any* p1);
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
 "estimate": "ITEMDATABASE::_GET_MODIFIER_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &int[]) -> bool: table DAT_14a922f40 like 0x8C34ACCDBCC0A7F5, 1401ec990 fills the array; noun guessed"
}
```
