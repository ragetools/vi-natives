---
ns: TASK
confidence: rage.tools exe-ghidra-medium
---
## _HAS_ROUTE_LOADED

```c
// 0x48218A70BA2B8590
BOOL _HAS_ROUTE_LOADED(int routeHash);
```

## Parameters
* **routeHash**:

## Return value

## Research
```json
{
 "rva": "0x04A88240",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hash -> 142e0fcf0 lookup (shared with _TRACK_GET_NUM_ROUTES, _CREATE_WAYPOINT_RECORDING_PLAYBACK) != null; callers wait on it beside GET_IS_WAYPOINT_RECORDING_LOADED",
 "estimate": "TASK::_HAS_ROUTE_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> 142e0fcf0 lookup in map DAT_14a4b9c58/60 (0x190-byte groups) != null; callers wait on it beside GET_IS_WAYPOINT_RECORDING_LOADED before 0xCB8C91AA3CBCB939(vehicle, hash, ...); between HAS_PED_GOT_WEAPON and _HAS_TRAIN_LOADED"
}
```
