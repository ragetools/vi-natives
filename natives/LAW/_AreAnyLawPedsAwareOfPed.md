---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_ANY_LAW_PEDS_AWARE_OF_PED

```c
// 0xCCDE4ED762A365A5
BOOL _ARE_ANY_LAW_PEDS_AWARE_OF_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82AF0",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(Ped) -> bool: 0x1403f1440(ped, out, 1) > 0, a search of table 0x149999c80 (up to 0x6c entries) for entries whose target handle (+0x2a78) is the ped; scripts wait on it for the player; sorts before ARE_WITNESSES_ACTIVE | third blind reading agrees: _ARE_ANY_LAW_PEDS_RESPONDING_TO_PED"
}
```
