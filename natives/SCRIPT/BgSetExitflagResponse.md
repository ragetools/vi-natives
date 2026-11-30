---
ns: SCRIPT
aliases: ["_0xC4758A2FB7A7EB71"]
confidence: rage.tools exe-ghidra-official
---
## BG_SET_EXITFLAG_RESPONSE

```c
// 0xC4758A2FB7A7EB71
void BG_SET_EXITFLAG_RESPONSE();
```

## Research
```json
{
 "rva": "0x04BF2590",
 "calls": 0,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Looks up the calling script thread and sets bit 1 at +0x3b0 (the exit acknowledgement); follows BG_IS_EXITFLAG_SET"
}
```
