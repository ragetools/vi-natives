---
ns: LAW
aliases: ["_GET_LAST_KNOWN_ESCAPE_COORDS_FOR_PED"]
confidence: rage.tools estimate low
---
## _GET_LAW_ALERT_COORDS

```c
// 0x1526D90058E77B0B
Entity _GET_LAW_ALERT_COORDS(Ped p0, int p1);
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
 "estimate": "LAW::_GET_LAW_ALERT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, int) -> Vector3 via 143eb0de0; one call site passes (PLAYER_PED_ID, Hash(\"law\")); companion of 0xF956. Noun guessed."
}
```
