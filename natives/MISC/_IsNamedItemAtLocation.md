---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_NAMED_ITEM_AT_LOCATION

```c
// 0x7A09D1B9D71BABC0
BOOL _IS_NAMED_ITEM_AT_LOCATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD4560",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_NAMED_ITEM_AT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Content-location record (142f04fe0) +8 visited with predicate 142efef20: any child whose name hash equals the arg; scripts pass a location hash and fixed hashes to classify the location; noun guessed"
}
```
