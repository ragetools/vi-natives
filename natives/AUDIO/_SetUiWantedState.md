---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_UI_WANTED_STATE

```c
// 0xBCE56FD471D1867C
void _SET_UI_WANTED_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF96A0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_UI_WANTED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> DAT_14ab73228+0x3128 (145f360a0); called with the new state right before A620; sorts after 971B, before _SET_USE_NULL_CONV_PED_FOR_VOICE"
}
```
