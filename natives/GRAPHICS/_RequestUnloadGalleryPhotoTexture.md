---
ns: GRAPHICS
aliases: ["_RESERVE_ASSET_SLOT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_UNLOAD_GALLERY_PHOTO_TEXTURE

```c
// 0xC00942940C1601B1
BOOL _REQUEST_UNLOAD_GALLERY_PHOTO_TEXTURE(int handle, BOOL p1);
```

## Parameters
* **handle**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C11B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(id, BOOL)->BOOL: same store lookup as 0x38CD, then 1428be200 posts command 7 if the entry is live and no such command is pending. One call in the same shared.cs class as 0x38CD; release reading guessed. | third blind reading agrees: _REQUEST_UNLOAD_PHOTO"
}
```
