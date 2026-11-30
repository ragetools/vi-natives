---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _LOAD_RENDER_PRESET

```c
// 0xA23F519231AA0FDD
void _LOAD_RENDER_PRESET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0F530",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_LOAD_RENDER_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "maps four hashes (incl. 'hunter') to ids 0xEB..0xEE (else 0x2AA), looks the id up in 0xC0-byte records of 14abcd238 and applies it via 145b63a70; script calls it when a flag is set, else 0x7FD1"
}
```
