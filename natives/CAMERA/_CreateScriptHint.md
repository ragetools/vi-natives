---
ns: CAMERA
aliases: ["_CREATE_CAMERA_OBJECT"]
confidence: rage.tools estimate low
---
## _CREATE_SCRIPT_HINT

```c
// 0x78F783259F24AAFF
Any _CREATE_SCRIPT_HINT();
```

## Return value

## Research
```json
{
 "rva": "0x03212BC0",
 "calls": 29,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CAMERA::_CREATE_SCRIPT_HINT",
 "estimate_confidence": "low",
 "estimate_evidence": "Zero-arg factory in the 0x3212 block. Scripts store it, check .IsRunning() and call .StartHint(&{hash,hash}, &params) on it, next to camera data dict loading; a camera hint object."
}
```
