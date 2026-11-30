---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _INSTRUCT_ELEVATOR_TO_CLOSE_DOORS

```c
// 0xE383B9CDB834430B
void _INSTRUCT_ELEVATOR_TO_CLOSE_DOORS(int elevator, Hash requester, BOOL toggle, float duration, int floor, BOOL p5);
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
 "rva": "0x03C19C60",
 "calls": 319,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "143c1e4d0: elevator state (shared with _GET_ELEVATOR_STATE) -> request type 1 added/removed in the per-elevator request list keyed by requester; scripts clear it with C2C6 and _CLEAR_ELEVATOR_QUEUE. Which door action type 1 is, is a guess.",
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_CLOSE_DOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: request type 1 through 142c11320 into the per-floor request list (+0x70/+0x78, entries {script, type, expiry, ?, bool}); nothing in the engine names the four types"
}
```
