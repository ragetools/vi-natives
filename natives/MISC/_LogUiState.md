---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_UI_STATE

```c
// 0xB632FA114CF4ED4F
void _LOG_UI_STATE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14610",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* (2 ints, 2 script strings, a value) -> 144c1e3c0: metric of vtable 0x146204120 (14263b340), name decoded 'UI_STATE' (xor i-0x80); posted with 140bb9650; after 0xB915 PLAYER_PROGRESS"
}
```
