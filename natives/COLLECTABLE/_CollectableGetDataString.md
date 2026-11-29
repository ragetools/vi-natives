---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_DATA_STRING

```c
// 0x6B68A1623F0CEE1E
BOOL _COLLECTABLE_GET_DATA_STRING(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF100",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_DATA_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (collectable, key, &out): data value vfunc +0x48 (4-byte value, scripts treat 0 as absent), category twin 0xE1799D7D31B0497C; sorts between INT and VECTOR, so STRING (a hash-string id) is a guess at the type word"
}
```
