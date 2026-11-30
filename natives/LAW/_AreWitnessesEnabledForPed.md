---
ns: LAW
aliases: ["_ARE_LAW_PEDS_ENABLED_FOR_TRAIN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_WITNESSES_ENABLED_FOR_PED

```c
// 0x9CA6B8E35DD3B90E
BOOL _ARE_WITNESSES_ENABLED_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82C50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "resolves ped, returns bit 1 of byte +0x13 of its law/wanted component (0x14053c150); one call site gates _ENABLE_DISPATCH_LAW_2(player,0) on it; sorts after ARE_WITNESSES_ACTIVE | third blind reading agrees: _ARE_WITNESSES_SUPPRESSED_FOR_PED"
}
```
