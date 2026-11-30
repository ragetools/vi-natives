---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus-3
---
## _ALLOW_PERSCHAR_AMBIENT_CONTROL

```c
// 0xC6A930DA49A1808C
void _ALLOW_PERSCHAR_AMBIENT_CONTROL(Entity perschar);
```

## Parameters
* **perschar**:

## Research
```json
{
 "rva": "0x04BC6700",
 "calls": 102,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "perschar node; unless another thread owns it (_DOES_THREAD_OWN_PERSCHAR path) clears bit 0 of +0x1A4 over the node tree and resets the spawned ped; scripts call it around _RELEASE_PERSCHAR_OWNERSHIP | third blind reading agrees: _ALLOW_PERSCHAR_AMBIENT_USE"
}
```
