---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_LOW"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOW

```c
// 0x760409C0C75079C0
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOW();
```

## Return value

## Research
```json
{
 "rva": "0x04503700",
 "calls": 24,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "FUN_145f18460 = manager +0x194 == 0; scripts set dialogue Low when true and High otherwise, combined with _IS_STORY_CHARACTER_TEMPERAMENT_LOW | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_LEVEL_LOW"
}
```
