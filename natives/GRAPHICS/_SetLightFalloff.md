---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_FALLOFF

```c
// 0x7EB0DE33FDE2E64E
void _SET_LIGHT_FALLOFF(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506990",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_FALLOFF",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,float) -> FUN_144512420: entry +0x4c, dirty +0x80; set to 2.5 when the light is created"
}
```
