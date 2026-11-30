---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_BELOW_HIGH"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_BELOW_GOOD

```c
// 0xBFAB5EA7388E1A98
BOOL _IS_PROTAGONIST_RELATIONSHIP_BELOW_GOOD();
```

## Return value

## Research
```json
{
 "rva": "0x045035C0",
 "calls": 14,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "player manager DAT_14a94b7a8 +0x194 < 2; +0x194 is the 0..3 level scripts map to frosty/neutral/good/great; scripts pick dialogue Low/medium on it | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_BELOW_HIGH"
}
```
