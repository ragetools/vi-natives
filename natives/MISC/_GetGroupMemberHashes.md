---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_GROUP_MEMBER_HASHES

```c
// 0xFE58E801D3E689E1
Any _GET_GROUP_MEMBER_HASHES(int id);
```

## Parameters
* **id**:

## Return value

## Research
```json
{
 "rva": "0x03E85960",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "int id -> record via 142b19000, returns a HashString[] (0xFB9ED3D410EDB0D9); scripts store it and test > 0. What the id names is unresolved. | blind second reading: _GET_GROUP_MEMBER_HASHES"
}
```
