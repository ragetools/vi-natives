---
ns: OBJECT
aliases: ["RELEASE_ALL_COMMERCE_ITEM_IMAGES", "REMOVE_ALL_PORTABLE_PICKUPS"]
confidence: rage.tools estimate low
---
## _REMOVE_ALL_PORTABLE_PICKUPS

```c
// 0x5B9DDC114B38F026
void _REMOVE_ALL_PORTABLE_PICKUPS();
```

## Research
```json
{
 "rva": "0x04C16210",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "OBJECT::_REMOVE_ALL_PORTABLE_PICKUPS",
 "estimate_confidence": "low",
 "estimate_evidence": "Walks pool DAT_14aad4560; for each entry whose entity passes 143b16bb0 (component +0x1f08 state checks) calls 1403c96c0, which deletes the entity unless flag 0x40. Called at the end of cleanup methods; which pool is a guess.",
 "scripthook_vi_guess": "RELEASE_ALL_COMMERCE_ITEM_IMAGES",
 "scripthook_vi_confidence": "inferred-medium"
}
```
