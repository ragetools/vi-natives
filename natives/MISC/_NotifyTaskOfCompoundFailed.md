---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _NOTIFY_TASK_OF_COMPOUND_FAILED

```c
// 0x6F04859F3376A6E7
void _NOTIFY_TASK_OF_COMPOUND_FAILED(Hash compound, Hash task);
```

## Parameters
* **compound**:
* **task**:

## Research
```json
{
 "rva": "0x03C0F810",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "builds compound event type 5 (14270b370(...,5,compound,task,0,0,1)) and posts it to the event queue DAT_14ab7f658; called in case 2 of a compound task state machine after 0x90D0/0x1D7F | third blind reading agrees: _NOTIFY_TASK_OF_COMPOUND_CHANGED"
}
```
