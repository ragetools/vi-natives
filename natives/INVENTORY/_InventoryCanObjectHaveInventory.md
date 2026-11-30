---
ns: INVENTORY
aliases: ["_INVENTORY_ALLOCATE_FOR_OBJECT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CAN_OBJECT_HAVE_INVENTORY

```c
// 0x35495A6A573B5D01
BOOL _INVENTORY_CAN_OBJECT_HAVE_INVENTORY(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89330",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves the object and returns whether it has a given entity component (145dc38b0 on the component manager); called only when _INVENTORY_GET_INVENTORY_ID_FROM_OBJECT returned -1, and the script bails out when false. | third blind reading agrees: _INVENTORY_CAN_OBJECT_HAVE_INVENTORY"
}
```
