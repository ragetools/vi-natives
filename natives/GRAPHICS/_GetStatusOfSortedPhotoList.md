---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_SORTED_PHOTO_LIST

```c
// 0xFBD63755D7BFF6D3
unsigned int _GET_STATUS_OF_SORTED_PHOTO_LIST();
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
 "estimate_evidence": "confidence:low: () -> 1428c0d30: fills a 0x20-int array from the photo module (1428bf990(1), 1428bdf90) and returns a status 0/1/2; shared script calls it once GET_STATUS_OF_SORTED_LIST_OPERATION is 0 after QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS, returns on 2 and reads the list with 0xC6DE7361B22171E9 on 0; same order caveat as 9608"
}
```
