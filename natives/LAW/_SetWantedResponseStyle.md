---
ns: LAW
aliases: ["_SET_WANTED_ACTION_STYLE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_WANTED_RESPONSE_STYLE

```c
// 0xC359E06DA2A87B62
void _SET_WANTED_RESPONSE_STYLE(int incidentId, Hash style);
```

## Parameters
* **incidentId**:
* **style**:

## Research
```json
{
 "rva": "0x03E919B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Validates the hash in the table 0x149e407b0 that _CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS also reads (0 allowed) and stores it at +0xb264 of a type-1 wanted incident; robbergetawaydriver passes Hash(\"aggressive\"). | adjudicated (B)"
}
```
