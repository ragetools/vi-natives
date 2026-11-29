---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_VISIBLE

```c
// 0xE998671F8936516F
void _SET_LIGHT_VISIBLE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506BE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,bool) -> FUN_1445122d0: entry byte +0x40, dirty +0x81; set to 1 when the light is created"
}
```
