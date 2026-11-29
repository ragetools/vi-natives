---
ns: DECORATOR
confidence: rage.tools exe-behaviour-medium
---
## _DECOR_RELEASE_REGISTER_LOCK

```c
// 0xB6D82EB7FC834996
void _DECOR_RELEASE_REGISTER_LOCK();
```

## Research
```json
{
 "rva": "0x03CDA6E0",
 "calls": 78,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): FUN_143cda910 sets DAT_1492df760 = 0; DECOR_REGISTER_LOCK (0x973E, FUN_143cda950) sets it to 1; scripts call this first, then _DECOR_REGISTER_NETWORKED, then DECOR_REGISTER_LOCK; bracket DECOR_REGISTER..DECOR_REMOVE (prefix DECOR_RE) excludes an _UNLOCK suffix, RDR2 DECOR_REMOVE_ALL does not fit 0/0"
}
```
