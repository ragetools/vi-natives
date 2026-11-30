---
ns: PATH
aliases: ["_GET_POSITION_AND_HEADING_NEAR_COORD"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_POSITION_BY_SIDE_OF_ROAD_USING_HEADING

```c
// 0xDDEDEFC91E014B73
BOOL _GET_POSITION_BY_SIDE_OF_ROAD_USING_HEADING(Vector3 coords, float heading, Vector3* outPosition, float* outHeading);
```

## Parameters
* **coords**:
* **heading**:
* **outPosition**:
* **outHeading**:

## Return value

## Research
```json
{
 "rva": "0x044692A0",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "141c879d0 on the path manager: closest vehicle node to coords favouring heading (14513bd30), then the same side-of-road offset helpers as GET_POSITION_BY_SIDE_OF_ROAD (1451b5e10/144eb5a60/144eb5a10); scripts teleport the entity to the result",
 "estimate": "PATH::_GET_POSITION_AND_HEADING_NEAR_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, heading, &outPos, &outHeading) -> bool; 141c87990 calls 141c879d0 on manager DAT_14a9e88c0; scripts feed node/entity position and heading and then teleport (0x15BCF836160842C5) to the result or clear vehicle tasks on failure; sorts just before GET_POSITION_BY_SIDE_OF_ROAD"
}
```
