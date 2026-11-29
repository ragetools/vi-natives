---
ns: HUD
confidence: rage.tools exe-behaviour+list
---
## DOES_TEXT_BLOCK_EXIST

```c
// 0xCF71285B5BAF0D63
BOOL DOES_TEXT_BLOCK_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BDBE0",
 "calls": 88,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "GTA V name (1 arg, bool); thunk_FUN_141ca17b0: lock DAT_14ab444b8, FUN_143758d90(id) (the 0x3758 localized-text module) -> FUN_1419cd380; every call site tests it before TEXT_BLOCK_REQUEST(id) or _CLEAR_DIALOGUE_HISTORY(id); sorts DOES_STREAMED_TXD_EXIST < it < DOES_TEXT_LABEL_EXIST"
}
```
