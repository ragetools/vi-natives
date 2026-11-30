---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _INSTRUCT_ELEVATOR_TO_OPEN_DOORS

```c
// 0xC2C63EA7453EAD41
void _INSTRUCT_ELEVATOR_TO_OPEN_DOORS(int elevator, Hash requester, BOOL toggle, float duration, int floor, BOOL p5);
```

## Parameters
* **elevator**:
* **requester**:
* **toggle**:
* **duration**:
* **floor**:
* **p5**:

## Research
```json
{
 "rva": "0x03C19DB0",
 "calls": 430,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "143c1e3b0: request type 0 into the elevator request list; scripts set it (1, 10000.0) when the player is in the elevator and clear it on cleanup with E383 and _CLEAR_ELEVATOR_QUEUE. OPEN_DOORS is a guess.",
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_OPEN_DOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: request type 0 (also creates the floor record); new: scripts pass 0x3E6850828449100F (current floor) as its floor argument, which fixes the parameter, not the verb; OPEN still rests on OpenElevatorActionData and the wait on the door ratio"
}
```
