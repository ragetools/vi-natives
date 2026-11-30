---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _CALL_ELEVATOR_TO_FLOOR

```c
// 0x7B2271320C996713
void _CALL_ELEVATOR_TO_FLOOR(int elevator, int floor, BOOL p2);
```

## Parameters
* **elevator**:
* **floor**:
* **p2**:

## Research
```json
{
 "rva": "0x03C189C0",
 "calls": 98,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Elevator lookup then floor record and request type 3 on the queue writer shared with _SUMMON_ELEVATOR_TO_FLOOR; scripts call it after _IS_ENTITY_IN_ELEVATOR or after SUMMON with floor 2. | third blind reading agrees: _CALL_ELEVATOR_TO_FLOOR"
}
```
