---
ns: MISC
aliases: ["_REMOVE_ROUTE"]
confidence: rage.tools estimate low
---
## _REMOVE_TRACK

```c
// 0x8FED2AE3D1F94C3E
void _REMOVE_TRACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D060",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_TRACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> 142e0f7e0 drops the hash from the two request lists 14a4bbfb4/14a4bbfc4 of the route system; scripts pass the route hash they gave _CREATE_WAYPOINT_RECORDING_PLAYBACK, at cleanup"
}
```
