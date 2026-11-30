---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _GET_BOUNDING_BOX_OF_SCRIPT_AREA

```c
// 0x6C016EBB332ED942
BOOL _GET_BOUNDING_BOX_OF_SCRIPT_AREA(int area, Any* outMin, Any* outMax);
```

## Parameters
* **area**:
* **outMin**:
* **outMax**:

## Return value

## Research
```json
{
 "rva": "0x03C19450",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Script area lookup; copies vectors +0x90 and +0xA0 into two out pointers, returns found; neighbour of _GET_BOUNDING_RADIUS_OF_SCRIPT_AREA.",
 "estimate": "MISC::_GET_BOUNDING_BOX_OF_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145daa560: area 144f1f810(id) -> copies vectors +0x90 and +0xA0 to the two out pointers, returns found; min/max reading of the pair is a guess (could be centre/extent)"
}
```
