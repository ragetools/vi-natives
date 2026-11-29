---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_AREA_HEIGHT

```c
// 0x96E1A749575028DD
void _SET_LIGHT_AREA_HEIGHT(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506830",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_AREA_HEIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,float) -> FUN_144512520: script light array DAT_14a02d000+0x28 (stride 0x90) +0x58, dirty +0x81; gamemodes sets 0.1 for type 2 and 1.0 for type 3 (with 0xF016 = 1.0); getter 0x0C1B0CE52D9F9DE1 reads it back; exact property unknown"
}
```
