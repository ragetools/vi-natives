---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _HALT_INTERACTION

```c
// 0xE269CCAD7058F5EE
void _HALT_INTERACTION(int interaction);
```

## Parameters
* **interaction**:

## Research
```json
{
 "rva": "0x045025D0",
 "calls": 1799,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction) -> sets bit 1 of +0x8C; scripts call it when the ped is dead, knocked out or in a vehicle, or on entering an anim scene; counterpart of 0x1E21. Verb invented. | third blind reading agrees: _HALT_INTERACTION"
}
```
