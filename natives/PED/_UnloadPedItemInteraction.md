---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNLOAD_PED_ITEM_INTERACTION

```c
// 0x93245F0797E99747
void _UNLOAD_PED_ITEM_INTERACTION(Ped p0, int id);
```

## Parameters
* **p0**:
* **id**:

## Research
```json
{
 "rva": "0x044CB6F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Finds the id in a hash map (+0x50/+0x58) on a ped component, drops the refcount of its object (destroying at 0), unlinks and frees the entry, count-1; scripts call it after DESTROY_MOBILE_PHONE_FOR_PED/DETACH_CARRIABLE_ENTITY. Noun guessed. | third blind reading agrees: _UNLOAD_PED_ITEM"
}
```
