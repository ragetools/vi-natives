---
ns: NETWORK
aliases: ["_NETWORK_GAMER_HANDLE_TO_STRING"]
confidence: rage.tools exe-ghidra-consensus
---
## _NETWORK_GET_DISPLAY_NAME_FROM_HANDLE

```c
// 0xE469432E8083F500
int _NETWORK_GET_DISPLAY_NAME_FROM_HANDLE(Any* gamerHandle, Any* outName);
```

## Parameters
* **gamerHandle**:
* **outName**:

## Return value

## Research
```json
{
 "rva": "0x04C14A10",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(gamer handle*, char[64]* out) -> clears out to \"\" (0x40 bytes) and imports the handle into a discarded local, returns 0 (lookup stripped); scripts call it for list members with no player index (255). | blind second reading: _NETWORK_GET_DISPLAY_NAME_FROM_HANDLE"
}
```
