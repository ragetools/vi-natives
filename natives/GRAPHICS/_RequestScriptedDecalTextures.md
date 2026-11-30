---
ns: GRAPHICS
aliases: ["_REQUEST_SCREEN_CAPTURE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_SCRIPTED_DECAL_TEXTURES

```c
// 0xC402774945653AA1
void _REQUEST_SCRIPTED_DECAL_TEXTURES(int decalType);
```

## Parameters
* **decalType**:

## Research
```json
{
 "rva": "0x03C11AE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int): looks the id up in the hash table 14ab3cc00 and runs callback 1439d5fb0 over each texture of the entry (1439d17a0). One call, with the decal type right before _ADD_DECAL_WITH_PARAMS in clubvideo.cs. | third blind reading agrees: _REQUEST_TEXTURES_FOR_DECAL_TYPE"
}
```
