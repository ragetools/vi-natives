---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_ALL_TERRITORY_DATA

```c
// 0x14530F74F9DD2614
Any _GET_ALL_TERRITORY_DATA();
```

## Return value

## Research
```json
{
 "rva": "0x03C08BD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> script array: 143c318d0 caches the thread's array type (hash 0xFB9ED3D410EDB0D9 in the thread +0x248 map, +0x268) and fills it with copies of every 0xf0-byte compound record of DAT_147bd1b90 (count DAT_147bd1b98); COMPOUND cannot sort after _GET_ALL_ENTITIES_WITH_TAG, TERRITORY can"
}
```
