---
ns: WATER
confidence: rage.tools estimate low
---
## _CLEAR_WATER_EFFECT_AREAS

```c
// 0x0FFFA09603F21411
void _CLEAR_WATER_EFFECT_AREAS();
```

## Research
```json
{
 "rva": "0x04A7FE50",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "WATER::_CLEAR_WATER_EFFECT_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 144abb670 clears array DAT_14a4dc080 (1458e76c0), the sibling of the 0x0DFE90FD03F21411 list at DAT_14a4dc030; discoverables calls it on cleanup; after 0x45E4, before 0x4EE5; same id family 03F21411 as the add/remove/reset natives; noun guessed"
}
```
