---
ns: STREAMING
aliases: ["_SET_VIEW_MODE_OVERRIDE"]
confidence: rage.tools estimate low
---
## _SET_VIEW_STREAMING_MODE

```c
// 0xF800DCFF50A3EC2B
void _SET_VIEW_STREAMING_MODE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD8C10",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_VIEW_STREAMING_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): stores bool*2 at +0x98 (old value to +0x9c) of the 0x2b95ea5e population/streaming system shared with SET_REDUCE_VEHICLE_MODEL_BUDGET; reaches camera near-clip helpers; scripts pass 0 with STOP_CODE_GAMEPLAY_HINT."
}
```
