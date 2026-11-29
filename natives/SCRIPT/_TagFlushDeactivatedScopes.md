---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_FLUSH_DEACTIVATED_SCOPES

```c
// 0xD061D7EC020433E7
void _TAG_FLUSH_DEACTIVATED_SCOPES(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04466310",
 "calls": 3416,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "141b7bec0 -> 141b7c060 -> 142a19910(mgr, scriptRecord, id, bool): iterates the record's pending scope array (+0x20, count +0x1c) that 0x30A139CBBDC97C89 fills, runs 1429995f0 with callback 142a19e40 (gets the bool) on each, then zeroes the count; called with 0 right after every APPLY/CLEANUP block (3336 of 3416 sites)"
}
```
