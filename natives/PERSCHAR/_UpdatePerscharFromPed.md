---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_PERSCHAR_FROM_PED

```c
// 0x6432F9AB2B49EBE8
void _UPDATE_PERSCHAR_FROM_PED(Entity perschar);
```

## Parameters
* **perschar**:

## Research
```json
{
 "rva": "0x04BDCC80",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1459d8980 resolves the perschar record and copies state from its ped (+0x38) into the record (+0x40), stamping a time. Scripts call it just before _RELEASE_PERSCHAR_OWNERSHIP on the same perschar. | third blind reading agrees: _UPDATE_PERSCHAR_FROM_PED"
}
```
