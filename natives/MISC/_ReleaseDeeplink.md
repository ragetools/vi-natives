---
ns: MISC
confidence: rage.tools estimate low
---
## _RELEASE_DEEPLINK

```c
// 0x98CB030ADFD471EF
void _RELEASE_DEEPLINK(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD5C30",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: 141d650f0 frees singleton DAT_147bb4f18 [0] (0x28-byte object), clears *DAT_147bb4f20, clears byte +0x10 when bool, and finishes [8] if set; always called after 0xA9D5 is true; sorts before RELEASE_PED_VISIBILITY_TRACKING"
}
```
