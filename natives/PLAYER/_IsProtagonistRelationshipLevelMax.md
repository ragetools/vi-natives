---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_MAX"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MAX

```c
// 0x0250A25D02FF11AC
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_MAX();
```

## Return value

## Research
```json
{
 "rva": "0x04503750",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "manager +0x194 == 3, the top level; gamemodes maps levels 0/1 to frosty/neutral and uses this to choose great at level 2+",
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_MAX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_1445156d0 = manager +0x194 == 3, the top value; followed by 0x2B97 (==1) and 0xA4C7 (==0), so MAX < MEDIUM < NONE keeps order; value meaning guessed"
}
```
