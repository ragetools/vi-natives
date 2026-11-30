---
ns: DATABINDING
aliases: ["DATABINDING_IS_ENTRY_VALID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _DATABINDING_REGISTER_TYPE

```c
// 0x5AF1636DA00F3260
BOOL _DATABINDING_REGISTER_TYPE(Any type);
```

## Parameters
* **type**:

## Return value

## Research
```json
{
 "rva": "0x044CD140",
 "calls": 230,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(type) -> bool: 1420f41d0 on databinding manager 149e24db0 resolves the type handle (14133bd70) and returns vtable +8 of it; 230 generated classes return it from Method_4 as 5AF1(this.GetType()), next to the 0x471E property visitor in Method_5. | third blind reading agrees: _DATABINDING_REGISTER_TYPE"
}
```
