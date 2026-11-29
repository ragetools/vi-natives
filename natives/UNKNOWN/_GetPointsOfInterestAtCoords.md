---
ns: UNKNOWN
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
 "estimate": "UNKNOWN::_GET_POINTS_OF_INTEREST_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec) -> script array of {hash, kind} (same element filler 144483ac0 and service 0x3b06... as B444/7D0E) via 1458bde30; scripts look for kind 0xA7BCE98F \"Property\" and then call 0BBF/34F8 on the hash; noun guessed to sort before 7B50"
}
```
