---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_HIDDEN_FLAG_OF_LOCATION

```c
// 0xD1BBE23BA6FE756F
BOOL _GET_HIDDEN_FLAG_OF_LOCATION(int location);
```

## Parameters
* **location**:

## Return value

## Research
```json
{
 "rva": "0x03CD2150",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "142f69120 returns bit 2 of byte +0x10 of the content location record (142f04fe0); scripts compare with a wanted value and call setter 0x4B5929AFD4A6BC22(location, value) when it differs. Flag meaning a guess. | blind second reading: _GET_HIDDEN_FLAG_OF_LOCATION"
}
```
