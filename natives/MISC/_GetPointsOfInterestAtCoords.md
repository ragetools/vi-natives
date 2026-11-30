---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_POINTS_OF_INTEREST_AT_COORDS

```c
// 0x70B3F63F7CD86634
Any _GET_POINTS_OF_INTEREST_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445E8C0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_POINTS_OF_INTEREST_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(coords)->script array of {hash, kind} records (type 0x3b0650ff3314bd3f, filler 144483ac0) via 1458bde30; scripts pass entity coords and search the entries for kind 'Property'; nouns guessed"
}
```
