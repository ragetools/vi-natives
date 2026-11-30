---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_SORTED_PHOTO_LIST

```c
// 0xFBD63755D7BFF6D3
Hash _GET_STATUS_OF_SORTED_PHOTO_LIST();
```

## Return value

## Research
```json
{
 "rva": "0x03C17230",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_STATUS_OF_SORTED_PHOTO_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "143c22840: fills a 0x20-entry array from the photo table (1428bdf90) and returns 0/1/2 status; shared.cs polls it until 2 in the gallery listing flow"
}
```
