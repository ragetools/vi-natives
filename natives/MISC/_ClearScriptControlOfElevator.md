---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_SCRIPT_CONTROL_OF_ELEVATOR

```c
// 0x56A85F0636EC3719
void _CLEAR_SCRIPT_CONTROL_OF_ELEVATOR(int elevator);
```

## Parameters
* **elevator**:

## Research
```json
{
 "rva": "0x03C18B10",
 "calls": 33,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Elevator lookup, removes and destroys its entry in a per-elevator object map; scripts call it after _CLEAR_ELEVATOR_QUEUE when moving, then zero their elevator variable. | third blind reading agrees: _CLEAR_SCRIPT_AREA_FROM_ELEVATOR"
}
```
