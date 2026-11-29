---
ns: MISC
confidence: rage.tools estimate medium
---
## TELEMETRY_SHOP_EXIT

```c
// 0xD7E9B1D714DD08B9
void TELEMETRY_SHOP_EXIT();
```

## Research
```json
{
 "rva": "0x044CB020",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::TELEMETRY_SHOP_EXIT",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR2 name; () -> 145eb7c00 sets DAT_1468becc0 = -1 and zeroes Guid DAT_1476cf3bc, undoing 0x4A08; called from the shop module's close path"
}
```
