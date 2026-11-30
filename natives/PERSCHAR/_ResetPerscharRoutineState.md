---
ns: PERSCHAR
aliases: ["_RESET_PERSCHAR_ACTIVITY_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PERSCHAR_ROUTINE_STATE

```c
// 0x2EE5142344976F73
void _RESET_PERSCHAR_ROUTINE_STATE(Entity persChar);
```

## Parameters
* **persChar**:

## Research
```json
{
 "rva": "0x04BD5360",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar handle) -> 1458da3b0: resolver 140445600, object +0x38: if +0xf0 == 7 sets 0 and calls 1413b1110; scripts call it after creating a perschar or before _RELEASE_PERSCHAR_OWNERSHIP; state noun guessed | blind second reading: _RESET_PERSCHAR_RELEASE_STATE"
}
```
