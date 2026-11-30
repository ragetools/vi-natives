---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_LOCKED"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOCKED

```c
// 0x7FDE211BF54D8DD8
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOCKED();
```

## Return value

## Research
```json
{
 "rva": "0x045036B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns manager DAT_14a94b7a8 byte +0x191, beside the +0x194 level readers; scripts read it with 0xD91F (+0x190) and return a fixed 2000 when set; lock meaning guessed | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOCKED"
}
```
