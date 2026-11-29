---
ns: HUD
confidence: rage.tools exe-behaviour+list-medium
---
## DOES_TEXT_LABEL_EXIST

```c
// 0x8BA6C1B45C849525
BOOL DOES_TEXT_LABEL_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BDC40",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "GTA V name (1 arg, bool); thunk_FUN_141cd5270: same text lock DAT_14ab444b8, FUN_14375d280(id, 1) != 0; scripts validate an id from dialogue-line natives (0x4561/0x2698) and return it only if this holds; sorts after DOES_TEXT_BLOCK_EXIST (CF71)"
}
```
