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
 "estimate_evidence": "Frees the current 0x28-byte record of singleton 0x147bb4f18, clears its flag byte when the bool is set and promotes a pending record; scripts call it (1) after 0xA9D50FC8EDC2D109 returns true."
}
```
