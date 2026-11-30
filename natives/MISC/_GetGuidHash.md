---
ns: MISC
aliases: ["_GET_HASH_OF_GUID"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_GUID_HASH

```c
// 0xC5DCDCD7FA57F0DE
unsigned int _GET_GUID_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E859B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "2-cell System.Guid: 14011bcf0/144fcb220 format the GUID into a 256-byte string, 144fc21d0 (GET_HASH_KEY's hasher) hashes it; scripts cast Cells2 guid fields and use the uint. Sorts before GET_HASH_KEY so not GET_HASH_OF_GUID.",
 "estimate": "MISC::_GET_HASH_OF_GUID",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: before GET_HANDLE_OF_PERSCHAR_OUTFIT; 2-cell System.Guid arg: 14011bcf0/144fcb220 format the GUID fields (dword, 2 words, 8 bytes) into a string, 144fc21d0 hashes it (joaat final mix x*9, ^>>11, +<<15); bracket GET_GROUND_Z_AND_NORMAL_FOR_3D_COORD..GET_HEADING_FROM_VECTOR_2D"
}
```
