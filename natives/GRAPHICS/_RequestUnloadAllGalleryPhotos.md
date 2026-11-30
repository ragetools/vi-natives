---
ns: GRAPHICS
aliases: ["_REQUEST_VFX_FLUSH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_UNLOAD_ALL_GALLERY_PHOTOS

```c
// 0x96C64CAEA84EF45C
void _REQUEST_UNLOAD_ALL_GALLERY_PHOTOS();
```

## Research
```json
{
 "rva": "0x03C11B30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No args: posts command 8 with no data to the same 1478cce70 store queue as 0x38CD/0xC009 (142878860, 142895d80). One call in gamemodes.cs cleanup after _STOP_SCRIPT_TIMER; meaning guessed. | third blind reading agrees: _REQUEST_UNLOAD_ALL_PHOTOS"
}
```
