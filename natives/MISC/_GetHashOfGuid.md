---
ns: MISC
confidence: rage.tools estimate medium
---
## _GET_HASH_OF_GUID

```c
// 0xC5DCDCD7FA57F0DE
unsigned int _GET_HASH_OF_GUID(Entity p0);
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
 "estimate": "MISC::_GET_HASH_OF_GUID",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: before GET_HANDLE_OF_PERSCHAR_OUTFIT; 2-cell System.Guid arg: 14011bcf0/144fcb220 format the GUID fields (dword, 2 words, 8 bytes) into a string, 144fc21d0 hashes it (joaat final mix x*9, ^>>11, +<<15); bracket GET_GROUND_Z_AND_NORMAL_FOR_3D_COORD..GET_HEADING_FROM_VECTOR_2D"
}
```
