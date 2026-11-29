---
ns: TXD
confidence: rage.tools exe-behaviour-medium
---
## _TEXTURE_REQUEST_HAS_LOADED

```c
// 0x5884F8A080EB112A
BOOL _TEXTURE_REQUEST_HAS_LOADED(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17C90",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(i64 txd key, int request id) -> bool: 14274d8b0 returns true if either is 0, else finds the key in the TXD store map (DAT_14ab42f08/18/20, store DAT_14ab42e88 as in HAS_STREAMED_TXD_LOADED) and returns slot object +0x30 -> [0] != 0 (dictionary present); scripts poll it and run their callback (key, id) when true; pair of 0xE8AC"
}
```
