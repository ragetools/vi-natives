---
ns: LAW
aliases: ["_FORGET_PED_CRIMES"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _END_LAW_RESPONSE_FOR_PED

```c
// 0x9016459C981FF906
void _END_LAW_RESPONSE_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E824F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves ped, then calls a virtual method on a law-system subobject; scripts call it on the player ped right after clearing crime record and wanted level. | third blind reading agrees: _END_LAW_PURSUIT_OF_PED"
}
```
