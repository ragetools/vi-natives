---
ns: PED
confidence: rage.tools estimate low
---
## _GET_EQUIPPED_ITEM_HASH_OF_LOCAL_PLAYER

```c
// 0x181FBBDEB92ED425
int _GET_EQUIPPED_ITEM_HASH_OF_LOCAL_PLAYER();
```

## Return value

## Research
```json
{
 "rva": "0x04BCAC40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PED::_GET_EQUIPPED_ITEM_HASH_OF_LOCAL_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args -> hash: local player comp FUN_144da6540 +0x1080, if flag +0xb4 bit 1, FUN_140bc0170(+0xf8) -> record -> **(+0x80); script stores it and passes it with HashString 0x255E422A to 0xAF373E716D510F6C; noun guessed"
}
```
