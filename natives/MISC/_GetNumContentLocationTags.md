---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_NUM_CONTENT_LOCATION_TAGS

```c
// 0x90B4E77CC07D8C75
unsigned int _GET_NUM_CONTENT_LOCATION_TAGS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2790",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(location hash) -> u32: content-location record (142f04fe0, table DAT_149e25070) +0x2c, the count of the hash list +0x30 that _ADD_CONTENT_LOCATION_TAG appends to; script loops i < n over 0xFA14(loc, i) == 0xD369C67C and calls _ADD_CONTENT_LOCATION_TAG when absent"
}
```
