---
ns: GRAPHICS
aliases: ["_REQUEST_FX_ASSET"]
confidence: rage.tools estimate low
---
## _REQUEST_GALLERY_PHOTO_TEXTURE

```c
// 0x38CDAD58BEC805F2
BOOL _REQUEST_GALLERY_PHOTO_TEXTURE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C11970",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "GRAPHICS::_REQUEST_GALLERY_PHOTO_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, BOOL)->BOOL: BOOL picks a type slot (0x400*(b+1)), the id is looked up in the 1478cce70 store; when found posts command 5 (load) to the queue. Script calls it when not yet loaded, then polls 0x3A44(id,1) for status. Photo noun guessed."
}
```
