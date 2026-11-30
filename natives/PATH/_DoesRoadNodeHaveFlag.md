---
ns: PATH
aliases: ["_DOES_PED_HAVE_STATE_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _DOES_ROAD_NODE_HAVE_FLAG

```c
// 0x6A8C223DC7097FB8
BOOL _DOES_ROAD_NODE_HAVE_FLAG(int nodeId, int flag);
```

## Parameters
* **nodeId**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x0445D340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "index < 25 and the node resolves (core shared with GET_VEHICLE_NODE_POSITION) -> tests that bit of the node's flags; story000 passes the result of _FIND_CLOSEST_VEHICLE_NODE and 8",
 "estimate": "PED::_DOES_PED_HAVE_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, index <= 0x18) -> bool: 141490fd0 resolves, then a per-index test; one call with 8; sorts before _DOES_SCENARIO_GROUP_EXIST_HASH"
}
```
