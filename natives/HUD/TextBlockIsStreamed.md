---
ns: HUD
confidence: rage.tools exe-behaviour+list
---
## TEXT_BLOCK_IS_STREAMED

```c
// 0x7DA0B9A687078D28
BOOL TEXT_BLOCK_IS_STREAMED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CB3B0",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash)->bool, inner 14375e5a0 under lock DAT_14ab444b8 like TEXT_BLOCK_IS_LOADED (14375e550): same slot lookup, but true only when a slot is NOT loaded (14511f110 false) and its request count word +0x20 != 0, i.e. requested and still streaming; scripts: if (!TEXT_BLOCK_IS_LOADED(h) && !this(h)) request; RDR2 name, sorts between IS_LOADED and REQUEST, untaken"
}
```
