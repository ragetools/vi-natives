---
ns: PATH
confidence: rage.tools estimate low
---
## _GET_POSITION_AND_HEADING_NEAR_COORD

```c
// 0xDDEDEFC91E014B73
BOOL _GET_POSITION_AND_HEADING_NEAR_COORD(Vector3 p0, float p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044692A0",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "PATH::_GET_POSITION_AND_HEADING_NEAR_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, heading, &outPos, &outHeading) -> bool; 141c87990 calls 141c879d0 on manager DAT_14a9e88c0; scripts feed node/entity position and heading and then teleport (0x15BCF836160842C5) to the result or clear vehicle tasks on failure; sorts just before GET_POSITION_BY_SIDE_OF_ROAD"
}
```
