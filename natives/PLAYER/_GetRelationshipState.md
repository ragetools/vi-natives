---
ns: PLAYER
aliases: ["_0x079CC8ACD422F8FD"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_RELATIONSHIP_STATE

```c
// 0x079CC8ACD422F8FD
int _GET_RELATIONSHIP_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04501810",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns raw int +0x194 of the protagonist relationship manager DAT_14a94b7a8 (whose bounds _SET_PROTAGONIST_RELATIONSHIP_LEVEL_* set); story000 switches on it | blind second reading: _GET_RELATIONSHIP_STATE"
}
```
