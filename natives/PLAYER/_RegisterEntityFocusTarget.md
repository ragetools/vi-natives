---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_FOCUS_TARGET

```c
// 0x11FC6C41BCF22916
unsigned int _REGISTER_ENTITY_FOCUS_TARGET(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04504990",
 "calls": 33,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_REGISTER_ENTITY_FOCUS_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> id: FUN_145e53bb0 builds the kind-4 entity descriptor (FUN_145071840, FUN_145224aa0 from struct f_0, the builder _REGISTER_ENTITY_INTERACTIVE_FOCUS uses) with the struct's ints and registers it through FUN_140ae5f50 (lock DAT_1478b1a40, not 0xB25C's pool); scripts fill the struct like the one for _REGISTER_GENERIC_INTERACTIVE_FOCUS and keep both ids side by side; must "
}
```
