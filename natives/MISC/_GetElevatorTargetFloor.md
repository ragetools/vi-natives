---
ns: MISC
aliases: ["_GET_ELEVATOR_STATUS"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_ELEVATOR_TARGET_FLOOR

```c
// 0xD14839772D837F40
int _GET_ELEVATOR_TARGET_FLOOR(int elevator);
```

## Parameters
* **elevator**:

## Return value

## Research
```json
{
 "rva": "0x03C19700",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Elevator instance +0xa0 int, -1 when absent; scripts compare it with small floor-like values (1,2,3,12). | blind second reading: _GET_ELEVATOR_TARGET_FLOOR"
}
```
