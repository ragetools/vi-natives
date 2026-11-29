---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ADD_LIGHT_SAMPLE

```c
// 0x11368BCD95E31E73
unsigned int _ADD_LIGHT_SAMPLE();
```

## Return value

## Research
```json
{
 "rva": "0x044FBE80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_ADD_LIGHT_SAMPLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int id: FUN_142361be0 appends a 0x90-byte entry to DAT_14a02d000's list (+0x24 count, +0x28 array) and returns its id; scripts pass the id to 0x0321DB0FF7E8A7FE and read an RGB from 0xE8F471CCECC1DDA3(id), then derive hue/saturation/value next to camera math; sorts after _ADD_INTERACTION_ENTITY_CONTEXT"
}
```
