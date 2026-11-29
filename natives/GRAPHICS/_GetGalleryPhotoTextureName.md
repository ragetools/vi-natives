---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_GALLERY_PHOTO_TEXTURE_NAME

```c
// 0x0DD94444C5DCA0B1
Entity _GET_GALLERY_PHOTO_TEXTURE_NAME(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0AD30",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(photo index, bool) -> 2 cells: 1428982b0 formats \"GALLERY_APP_%d\" or \"GALLERY_APP_%d_MAX\" by bit 11 of the gallery flags from 1428bf990 (which also encodes the current character by player model), returned as string object 144f66800 + hash 144fc2180; scripts call it on photo-list entries with 1; GALLERY from the string, sorts after _GET_FACTION_STANDING_OF_ENTITY"
}
```
