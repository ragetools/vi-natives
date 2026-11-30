---
ns: GRAPHICS
aliases: ["REQUEST_EARLY_LIGHT_CHECK"]
confidence: rage.tools estimate low
---
## _REQUEST_GALLERY_PHOTO_LIST

```c
// 0xBF720201793E14A2
void _REQUEST_GALLERY_PHOTO_LIST();
```

## Research
```json
{
 "rva": "0x03C11930",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REQUEST_GALLERY_PHOTO_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: 143c29500 clears the 1478cda80 handle list, collects every handle of type slot 1 from the 1478cce70 store and posts a command for them (142895d80 queue). One call, once GET_STATUS_OF_SORTED_LIST_OPERATION returns 0; photo meaning guessed."
}
```
