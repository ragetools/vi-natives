---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_JURISDICTION_AT_COORDS

```c
// 0x59419E5A4F5129FB
unsigned int _GET_JURISDICTION_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E860C0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_GET_JURISDICTION_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Vector3 -> area id (1456f4350/140ba4f70); result feeds 0679/FB7F and 0x285428D4; the word jurisdiction rests on the bracket GET_ITEMSET_SIZE..GET_KEY_FOR_ENTITY_IN_ROOM"
}
```
