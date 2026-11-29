---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_NUM_PERSCHAR_SLOTS_IN_CONTENT_LOCATION

```c
// 0x04B1499DB603A82E
unsigned int _GET_NUM_PERSCHAR_SLOTS_IN_CONTENT_LOCATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD27F0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(location hash) -> u32: *(location record) sub-object (142f6a010) +0x2c, the count of its 0x20-byte slots +0x30; scripts loop i < n calling 0x7C18({loc,i}) and feed the result to _QUERY_PERSCHAR_INDEX_FROM_HASH/_GET_PERSCHAR_PED_INDEX; must sort after 0x90B4"
}
```
