---
ns: GRAPHICS
aliases: ["_GET_STATUS_OF_TRANSFER_PHOTO"]
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_GALLERY_PHOTO_TEXTURE

```c
// 0x3A44BF3B9E8247F2
int _GET_STATUS_OF_GALLERY_PHOTO_TEXTURE(int p0, BOOL p1);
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
 "estimate": "GRAPHICS::_GET_STATUS_OF_GALLERY_PHOTO_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c22800: builds key 0x400+BOOL*0x400+mode*0x10 and finds the slot's request in table 0x1478cce70; 2 when absent, else 1 while pending or 0/2 from 1428be290; shared.cs branches on 1/2 after 0x38CDAD58BEC805F2"
}
```
