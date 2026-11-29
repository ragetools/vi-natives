---
ns: PLAYER
confidence: rage.tools estimate medium
---
## _UNREGISTER_INTERACTIVE_FOCUS

```c
// 0x0F47A25C1177B3F4
void _UNREGISTER_INTERACTIVE_FOCUS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A3C0",
 "calls": 1739,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTIVE_FOCUS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: before UNREGISTER_INTERACTION_GROUP; (int* handle) -> FUN_1411a3ea0(*h,0): releases a ref-counted pooled handle and zeroes the variable; handles come from 0xB25C555AF7717B77(entity) and 0x2C9D74213EE6EBC6(struct holding focus_default), which sit in the REGISTER_ range; neighbour vocabulary DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET"
}
```
