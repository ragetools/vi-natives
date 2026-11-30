---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_BOOL"]
confidence: rage.tools estimate low
---
## _PARSEDDATA_VALUE_GET_ANY

```c
// 0xEE789FBD9C38EDF3
BOOL _PARSEDDATA_VALUE_GET_ANY(int p0, int p1, Any* p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CD50C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "DATAFILE::_PARSEDDATA_VALUE_GET_ANY",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds file/node (143ce0570), then 141a04160 reads a 64-bit value from a type-5 (string table), type-3 (int) or type-2 entry into *out; script wrapper returns out or a default; the type word is a guess"
}
```
