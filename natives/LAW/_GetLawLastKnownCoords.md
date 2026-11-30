---
ns: LAW
aliases: ["_GET_LAST_KNOWN_HIDING_COORDS_FOR_PED"]
confidence: rage.tools estimate low
---
## _GET_LAW_LAST_KNOWN_COORDS

```c
// 0xF956E9F9C834CCDA
Entity _GET_LAW_LAST_KNOWN_COORDS(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E864E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "LAW::_GET_LAW_LAST_KNOWN_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, int, bool) -> Vector3 via 143eb0d50, which reaches law helpers shared with _GET_TIME_SINCE_LAST_SEEN_BY_LAW; companion of 0x1526. Noun guessed."
}
```
