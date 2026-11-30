---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _GRANT_INTERACTION

```c
// 0x1E2183CFA8476A5B
void _GRANT_INTERACTION(int interaction);
```

## Parameters
* **interaction**:

## Research
```json
{
 "rva": "0x04502530",
 "calls": 843,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction) -> clears bit 1 of +0x8C of the interaction (class 0xD5CBB7E8); scripts call it when the ped is alive and not in a vehicle, and 0xE269 (sets it) otherwise. Verb invented. | third blind reading agrees: _GRANT_INTERACTION"
}
```
