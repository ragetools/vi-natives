---
ns: PED
aliases: ["CLONE_PED_ALT"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLONE_PED_ALT_ASYNC

```c
// 0xF6BF758C39719D5A
Any _CLONE_PED_ALT_ASYNC(Ped p0, BOOL p1, BOOL p2, BOOL p3, BOOL p4, Any cancelToken, int typeHandle);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04BC89C0",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(ped, b, b, -, b, token, type) -> Task: clone core FUN_145c4f370(ped, 0, b, b, b, 6) with async completion; identical to 0x8028 except that flag 0; scripts await it for a Handle | blind second reading: _CLONE_PED_ALT_ASYNC"
}
```
