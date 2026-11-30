---
ns: SCRIPT
confidence: rage.tools exe-ghidra-adjudicated
---
## _WORLD_STATE_REQUEST

```c
// 0xAAFE785D7DF794DE
BOOL _WORLD_STATE_REQUEST(Hash worldState, int requesterId, Hash p2, Hash p3);
```

## Parameters
* **worldState**:
* **requesterId**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CDA010",
 "calls": 74,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Same world-state lookup; 0x141df8350 adds or updates the requester's entry (p2, p3) at priority 5 and makes it active when 0x1438043f0 allows; returns whether the state exists; scripts pass their own script hash. | adjudicated (A)"
}
```
