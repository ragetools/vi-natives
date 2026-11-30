---
ns: MISC
aliases: ["_ENABLE_ELEVATOR_SCRIPT_CONTROL"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _DISABLE_PLAYER_CONTROL_OF_ELEVATOR

```c
// 0xBB645630B481D399
void _DISABLE_PLAYER_CONTROL_OF_ELEVATOR(int elevator, BOOL toggle);
```

## Parameters
* **elevator**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C18D10",
 "calls": 442,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Writes a per-elevator override record {byte,byte,int} (removed at defaults); scripts set 1 when taking an elevator under script control (with 0xC2C63EA7) and 0 in cleanup. | third blind reading agrees: _DISABLE_PLAYER_CONTROL_OF_ELEVATOR"
}
```
