---
ns: CAMERA
aliases: ["_REVOKE_CAMERA_EFFECT"]
confidence: rage.tools estimate low
---
## _REVOKE_SCREEN_FADE_OUT

```c
// 0x4CEEDCC24AA10604
void _REVOKE_SCREEN_FADE_OUT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6350",
 "calls": 247,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "CAMERA::_REVOKE_SCREEN_FADE_OUT",
 "estimate_confidence": "low",
 "estimate_evidence": "Builds a ref-counted request {time, id} and posts it to manager 0x14a9ec928 domain 3 via FUN_141dc5300 (stop side of the 0xF9D8 family); scripts pass script hash, 1500 ms, 21 after fades."
}
```
