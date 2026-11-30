---
ns: MISC
aliases: ["_IS_POOLED_AUDIO_HANDLE_VALID"]
confidence: rage.tools estimate low
---
## _IS_PERSISTENT_SCRIPT_HANDLE_VALID

```c
// 0x4209689154932E5E
BOOL _IS_PERSISTENT_SCRIPT_HANDLE_VALID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF65E0",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_PERSISTENT_SCRIPT_HANDLE_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "145f360d0: 2-cell handle resolved through the thread object manager (141a0d960); returns !byte +0x1d8 (released); scripts recreate the handle via 0x9E922CE0 when false and release it via 0xBB809691 when true"
}
```
