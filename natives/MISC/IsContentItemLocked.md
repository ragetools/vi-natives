---
ns: MISC
confidence: rage.tools estimate low
---
## IS_CONTENT_ITEM_LOCKED

```c
// 0x42123B112A826BCC
BOOL IS_CONTENT_ITEM_LOCKED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3EC0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::IS_CONTENT_ITEM_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> true when present in the 0x50-byte-entry map DAT_1492dff90/98 (thunk_FUN_142ace760); scripts: if !this(h) call 0x0F64267B5E4B98B2(h) (a START_/STAT_ handler at 0x3cd9190); GTA V name fits the bracket and the (Hash) -> BOOL shape, but whether presence means locked is not shown"
}
```
