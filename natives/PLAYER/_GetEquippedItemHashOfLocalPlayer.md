---
ns: PLAYER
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
 "estimate": "PLAYER::_GET_EQUIPPED_ITEM_HASH_OF_LOCAL_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "local player comp FUN_144da6540 +0x1080, when +0xb4 bit 1 set resolves entity +0xf8 to a record and returns **(+0x80); one script stores the nonzero hash"
}
```
