---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _INHIBIT_INTERACTION

```c
// 0x5960D85E51D7D4E1
void _INHIBIT_INTERACTION(int interaction);
```

## Parameters
* **interaction**:

## Research
```json
{
 "rva": "0x045029D0",
 "calls": 363,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction) -> sets bit 5 of +0x8C right after an interaction is configured (_REGISTER_INTERACTION_ON_TRIGGERED), cleared later by 0x9D69. Verb invented. | third blind reading agrees: _INHIBIT_INTERACTION"
}
```
