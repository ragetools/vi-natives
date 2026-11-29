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
 "estimate_evidence": "confidence:low: (hash): 143c2afe0 maps four hashes (0x92D05850, 0xBFD7A2F0, 0xFD707EDE \"hunter\", 0x7A5A6C19) to ids 0xED/0xEB/0xEC/0xEE (else 0x2AA) and FUN_1440574f0(id) looks the id up in the 0xC0-byte table DAT_14abcd238 and loads a resource (145b63a70) into DAT_1499a2f70/80; caller pairs it with 0x7FD1 (0 args, U range) and toggles _DISABLE_FAR_ARTIFICIAL_LIGHTS and region/water vfx in the sam"
}
```
