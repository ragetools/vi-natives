---
ns: MISC
aliases: ["_IS_POINT_IN_PLACE_OF_TYPE"]
confidence: rage.tools estimate low
---
## _IS_POINT_IN_AREA_TYPE

```c
// 0xEF7CC25AAD09B971
BOOL _IS_POINT_IN_AREA_TYPE(Any p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445FE50",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_POINT_IN_AREA_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "(&coords, kind)->bool via estate code 142b21c20 (140c89a20) under the estate registry lock; scripts pass player/ped coords with Hash('Property'), next to IS_VALID_INTERIOR; nouns guessed"
}
```
