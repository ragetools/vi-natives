---
ns: MISC
confidence: rage.tools estimate low
---
## _CREATE_KEY_SET

```c
// 0x62B782D3EC007F84
Any _CREATE_KEY_SET(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03ED6F10",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_CREATE_KEY_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (array of 16-byte entries, count) -> object: FUN_140d6a0d0 allocates 0x40/0x48-byte objects and copies count entries (hash pairs with swapped halves plus a type byte) into a 12-byte stack array; one program builds triples of (0xF791A95F|id, 0x98E1750C|id, 0x7AAA9F60|id) entries; no bracket; purpose unknown"
}
```
