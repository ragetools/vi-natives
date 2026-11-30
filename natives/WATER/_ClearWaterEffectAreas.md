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
 "estimate_evidence": "144abb670 resets two global records (14a509240/14a7299a0 = 1, their +0x88/+0x108 = 0); discoverables calls it with siblings 0x0FFFB.../0x0FFFC... on the reservoir terminal map-state cleanup. Subsystem guessed."
}
```
