---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_GAME_MODE_HASH

```c
// 0xA35DCD7409FEFE79
void _GET_CURRENT_GAME_MODE_HASH(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C091F0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&out) -> 143c313e0 writes singleton DAT_14aae3b70 +0x40; scripts compare it with \"story000\" 0x5B5EEFFE. The name must sort before A411's, hence _HASH"
}
```
