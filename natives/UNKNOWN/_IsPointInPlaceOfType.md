---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _IS_POINT_IN_PLACE_OF_TYPE

```c
// 0xEF7CC25AAD09B971
BOOL _IS_POINT_IN_PLACE_OF_TYPE(Any* p0, unsigned int p1);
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
 "estimate": "UNKNOWN::_IS_POINT_IN_PLACE_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&vec, kind hash) -> bool via estate code 142b21c20; scripts pass the player's or a ped's coords with 0xA7BCE98F \"Property\", next to IS_VALID_INTERIOR; nouns guessed"
}
```
