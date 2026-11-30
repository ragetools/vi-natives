---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_HIGH"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_HIGH

```c
// 0x618C23260BB535A9
BOOL _IS_PROTAGONIST_RELATIONSHIP_HIGH();
```

## Return value

## Research
```json
{
 "rva": "0x04503660",
 "calls": 23,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "FUN_144515710 = manager +0x194 > 1, same test as 0x4007; scripts set dialogue variable 0x2483FA5D to High when true and Low otherwise | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_LEVEL_HIGH"
}
```
