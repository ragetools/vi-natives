---
ns: TASK
confidence: rage.tools estimate low
---
## _ARE_ANIM_ITEM_ASSETS_STREAMED

```c
// 0x883D8E185F579543
int _ARE_ANIM_ITEM_ASSETS_STREAMED();
```

## Return value

## Research
```json
{
 "rva": "0x04953210",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "TASK::_ARE_ANIM_ITEM_ASSETS_STREAMED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 1: constant-1 stub (bytes MOV qword [ret],1; RET); B407AF85 skips 0x2D63's dictionary lookup unless it is 0; name guessed from that use"
}
```
