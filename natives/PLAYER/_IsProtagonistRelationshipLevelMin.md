---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_NONE"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MIN

```c
// 0xA4C7A256FEF781ED
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MIN();
```

## Return value

## Research
```json
{
 "rva": "0x045037F0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "FUN_144515690 = manager +0x194 == 0 (same test as 0x7604 through another helper); scripts branch to a distinct state and conversation on it | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_LEVEL_NONE"
}
```
