---
ns: UIAPPS
confidence: rage.tools exe-behaviour-medium
---
## _UIAPP_GET_HANDLE_BY_HASH

```c
// 0x89ED4E3CEB6ADDBD
Any _UIAPP_GET_HANDLE_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CD3B0",
 "calls": 76,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(appHash)->object: FUN_145c1c9b0 ensures its script class (FUN_145c1ca10), takes an instance from DAT_149e24b00 and stores the hash at +0x10; called with joaat map 0x8646B488 and pause_menu 0x01C46AD2, result checked with type_E1618648135722AA.Method_4; follows 0x5CD6 registration"
}
```
