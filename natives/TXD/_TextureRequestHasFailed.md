---
ns: TXD
confidence: rage.tools exe-behaviour-medium
---
## _TEXTURE_REQUEST_HAS_FAILED

```c
// 0xE8AC2129CAFCF569
BOOL _TEXTURE_REQUEST_HAS_FAILED(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17C30",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(i64 txd key, int request id) -> bool: 144c188f0 = !0x5884(...) && 14274f510(id) finds the id in the 32-entry request-status log 0x1477be5f8 (entries (time, id, status), written by 14274f170) with status == 3; the key is looked up in the TXD store map DAT_14ab42f08/18/20 that HAS_STREAMED_TXD_LOADED and DOES_STREAMED_TXD_EXIST use; scripts call it only after 0x5884 is false, then give up; the noun"
}
```
