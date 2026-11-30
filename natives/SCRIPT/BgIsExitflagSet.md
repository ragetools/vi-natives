---
ns: SCRIPT
aliases: ["_0x39CE54E0DDC713C1"]
confidence: rage.tools exe-ghidra-official
---
## BG_IS_EXITFLAG_SET

```c
// 0x39CE54E0DDC713C1
BOOL BG_IS_EXITFLAG_SET();
```

## Return value

## Research
```json
{
 "rva": "0x04BF2500",
 "calls": 0,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Looks up the calling script thread and returns whether its state at +0x3a8 is 1; pairs with BG_SET_EXITFLAG_RESPONSE, between the BG getters"
}
```
