---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_MICROGAME_OVER

```c
// 0xBA43A917EB3B7F52
void _LOG_MICROGAME_OVER(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14570",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* (7 ints) -> 144c1e450: metric of vtable 0x146203cf0 (142633740), name decoded 'MICROGAME_OVER' (add 0x29-i); posted with 140bb9650; next is wave-3 0xB915, whose metric decodes to 'PLAYER_PROGRESS' (so _LOG_PLAYER_PROGRESS)"
}
```
