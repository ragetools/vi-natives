---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_TRANSFER_PHOTO

```c
// 0x3A44BF3B9E8247F2
int _GET_STATUS_OF_TRANSFER_PHOTO(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C17280",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_STATUS_OF_TRANSFER_PHOTO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot, BOOL) -> 143c22800: key 0x400 + BOOL<<10 + mode<<4 (1428c0d90, mode byte 0x1478d3cb8) looked up with the slot in the request table 0x1478cce70 (1428be660); 2 when absent, else the request status (1428be4b0); scripts call it right after 0x38CDAD58BEC805F2(photo, 1) and branch on 0 / 1; which transfer is a guess; same order caveat as 9608"
}
```
