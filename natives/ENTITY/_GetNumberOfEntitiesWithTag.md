---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_NUMBER_OF_ENTITIES_WITH_TAG

```c
// 0xE692F121AA0A2CCA
unsigned int _GET_NUMBER_OF_ENTITIES_WITH_TAG(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0BB00",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag hash, type mask, filter) -> 143c2e2c0: same tag registry (140865e00) and type-bit filter as 19AB, returns the count; scripts test > 0. Between GET_MATCHING_ENTITIES and GET_NUMBER_OF_FIRES_IN_RANGE"
}
```
