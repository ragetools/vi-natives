---
ns: MISC
confidence: rage.tools estimate low
---
## _UNREGISTER_WORLD_STATE_REQUEST

```c
// 0x684AEED2590D8249
void _UNREGISTER_WORLD_STATE_REQUEST(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD9FC0",
 "calls": 102,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_UNREGISTER_WORLD_STATE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order: handler 0x3cd9fc0 lies after STOP_RENDERING_SCRIPT_CAMS_USING_CATCH_UP, STOP_SCRIPT_GLOBAL_SHAKING and _UNLOAD_CAMERA_DATA_DICT (0x3cd9b40) in the same sorted run, so the first-pass RELEASE_ cannot hold; 0x143cdb030: (hash, requester) -> 0x1417ebf80 table 0x14a9516a8 -> 0x141bf2130 removes the requester; 0xAAFE (hash, requester, stateA, stateB) right after it is "
}
```
