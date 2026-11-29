---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_UNREGISTER_SCOPE_SPAWNED_CALLBACK

```c
// 0x2C29F2791C7BBDAD
void _TAG_UNREGISTER_SCOPE_SPAWNED_CALLBACK();
```

## Research
```json
{
 "rva": "0x044686C0",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "141b57760: same as 52BD on record +0x2c, the delegate set by 0x925DAE1ED40BB5A1 (141b76240); that callback receives each item with its type (perschar 0x041F8F66, ped, vehicle); +0x20 before +0x2c matches handler order"
}
```
