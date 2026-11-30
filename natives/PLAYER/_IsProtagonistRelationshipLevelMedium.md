---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_MEDIUM"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MEDIUM

```c
// 0x2B97DF47AF6EA711
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MEDIUM();
```

## Return value

## Research
```json
{
 "rva": "0x045037A0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "manager +0x194 == 1; scripts choose High dialogue with it or 0x618C, Low when neither it nor the ==0 reader holds | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MEDIUM"
}
```
