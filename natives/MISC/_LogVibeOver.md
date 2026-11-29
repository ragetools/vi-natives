---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_VIBE_OVER

```c
// 0xB82E05472CF0134E
void _LOG_VIBE_OVER(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C146B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* (about 0x2a cells, several strings) -> 144c1e0d0 -> 140bb9c00: metric of vtable 0x1462036f0, name decoded 'VIBE_OVER' (add 0xb-i); posted with 140bb9650; last metric of the run"
}
```
