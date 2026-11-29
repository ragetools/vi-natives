---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LIGHT_RELATIVE_TO_CAMERA

```c
// 0xA5D62948F380AB65
BOOL _GET_LIGHT_RELATIVE_TO_CAMERA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500510",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LIGHT_RELATIVE_TO_CAMERA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light) -> bool: FUN_144517640 = byte +0x42 of light record DAT_14a02d000+0x28[i*0x90]; gamemodes combines it with 0xC9FF (byte +0x41) as a mutually exclusive 3-state UI option (0 neither, 1 +0x41, 2 +0x42); which anchoring mode +0x42 is rests on that one site"
}
```
