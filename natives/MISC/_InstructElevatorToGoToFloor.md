---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _INSTRUCT_ELEVATOR_TO_GO_TO_FLOOR

```c
// 0x5C92280F8C31EFBB
void _INSTRUCT_ELEVATOR_TO_GO_TO_FLOOR(int elevator, Hash requester, BOOL toggle, float duration, int floor);
```

## Parameters
* **elevator**:
* **requester**:
* **toggle**:
* **duration**:
* **floor**:

## Research
```json
{
 "rva": "0x03C19CD0",
 "calls": 324,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "143c1e470: request type 3 into the elevator request list; floor -1 picks the floor nearest the requester; scripts call (elevator, script, 1, -1.0, -1) then _GET_CAR_ENTITY_OF_ELEVATOR.",
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_GO_TO_FLOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: request type 3; most calls are (elevator, owner, 1, -1.0, floor or -1 = nearest floor to the requester's position)"
}
```
