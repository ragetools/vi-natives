---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_LAST_KNOWN_ESCAPE_COORDS_FOR_PED

```c
// 0x1526D90058E77B0B
Entity _GET_LAST_KNOWN_ESCAPE_COORDS_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E86450",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "LAW::_GET_LAST_KNOWN_ESCAPE_COORDS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> Vector3 via 143eb0de0; pair of F956; only the bracket after GET_KEY_FOR_ENTITY_IN_ROOM and the model guess support the noun"
}
```
