---
ns: MISC
aliases: ["GET_CURRENT_POSIX_DATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_CURRENT_GAME_MODE_VARIANT

```c
// 0x22844464E328C28F
void _GET_CURRENT_GAME_MODE_VARIANT(Any* outValue);
```

## Parameters
* **outValue**:

## Research
```json
{
 "rva": "0x03C092A0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "145efbd10 writes the dword at singleton 0x14aae3b70 +0x108 (same object the game-mode natives read) to *out. shared.cs calls it twice and uses a non-zero result as a struct field; exact meaning unknown. | blind second reading: _GET_CURRENT_GAME_MODE_SETTINGS"
}
```
