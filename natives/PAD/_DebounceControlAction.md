---
ns: PAD
aliases: ["_0xDD8467BEF78551EA"]
confidence: rage.tools exe-ghidra-consensus
---
## _DEBOUNCE_CONTROL_ACTION

```c
// 0xDD8467BEF78551EA
void _DEBOUNCE_CONTROL_ACTION(int control, Hash action);
```

## Parameters
* **control**:
* **action**:

## Research
```json
{
 "rva": "0x04BC9230",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(control, action hash): resolves the action in the pad manager and resets each bound source's state (FUN_1441cb550); scripts call it for INPUT_AIM / INPUT_SCRIPT_LT/RT before re-creating a control request so a held button is not re-read | blind second reading: _DEBOUNCE_CONTROL_ACTION"
}
```
