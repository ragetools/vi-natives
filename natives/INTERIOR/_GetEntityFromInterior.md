---
ns: INTERIOR
confidence: rage.tools estimate low
---
## _GET_ENTITY_FROM_INTERIOR

```c
// 0xE981890A1D04A3A6
Any _GET_ENTITY_FROM_INTERIOR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E85420",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INTERIOR::_GET_ENTITY_FROM_INTERIOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interior handle, hash) -> handle: interior pool DAT_149e576c8, list at +0xfc/+0x100 searched for the hash (141425530), object +0xc8 -> 142663890 -> 140aeb590 pool DAT_14abc47d8 -> script handle; used with GET_INTERIOR_AT_COORDS, IS_VALID_INTERIOR, SET_ENTITY_VISIBLE; sorts between _GET_ELEMENTS_OF_OUTFIT and _GET_ENTITY_FROM_ITEM"
}
```
