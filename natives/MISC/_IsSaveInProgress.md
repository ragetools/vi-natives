---
ns: MISC
aliases: ["_IS_SAVE_OPERATION_PENDING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_SAVE_IN_PROGRESS

```c
// 0xF5B05E48C919637E
BOOL _IS_SAVE_IN_PROGRESS();
```

## Return value

## Research
```json
{
 "rva": "0x044600C0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "True when savegame state 149df77c4 == 6 or any queued operation in the 24-slot savegame ring 1478ccca0 reports busy (vfunc +0x18); scripts check it with 0x0F62/0xCAF5 before saving | third blind reading agrees: _IS_SAVE_IN_PROGRESS"
}
```
