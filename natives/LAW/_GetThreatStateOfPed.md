---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_THREAT_STATE_OF_PED

```c
// 0xD12B57E626BBC4B2
int _GET_THREAT_STATE_OF_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87EA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves the ped, reads its law component (shared with GET_MAX_WANTED_LEVEL) field +0xCC80; without the component returns 3 or 0 by a ped check. coastguardsnifferdog switches on the player's value 1..3. Noun guessed. | third blind reading agrees: _GET_THREAT_STATE_OF_PED"
}
```
