---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _INSTRUCT_ELEVATOR_TO_HOLD

```c
// 0x5AA9D48EB12EA410
void _INSTRUCT_ELEVATOR_TO_HOLD(int elevator, Hash requester, BOOL toggle, float duration, int floor);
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
 "rva": "0x03C19D40",
 "calls": 142,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "143c1e410: request type 2 into the elevator request list (same path as the other three request natives); scripts clear it next to C2C6/E383/_CLEAR_ELEVATOR_QUEUE. HOLD is a guess for type 2.",
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_HOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: request type 2; the meaning of type 2 is a guess"
}
```
