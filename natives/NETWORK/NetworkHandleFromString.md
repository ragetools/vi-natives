---
ns: NETWORK
confidence: rage.tools exe-ghidra-medium-official
---
## NETWORK_HANDLE_FROM_STRING

```c
// 0x16F673F7EF8D8444
void NETWORK_HANDLE_FROM_STRING(const char* p0, Any* gamerHandle);
```

## Parameters
* **p0**:
* **gamerHandle**:

## Research
```json
{
 "rva": "0x04C14E00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(string, handle*) -> parses \"%I64X %u\"/\"%I64d %u\"/\"%I64X\"/\"%I64d\" into a gamer handle and exports it to the script handle; sits between NETWORK_HANDLE_FROM_PLAYER and NETWORK_HANDLE_FROM_USER_ID.",
 "estimate": "NETWORK::NETWORK_HANDLE_FROM_STRING",
 "estimate_confidence": "low"
}
```
