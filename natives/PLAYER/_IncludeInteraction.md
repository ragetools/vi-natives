---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _INCLUDE_INTERACTION

```c
// 0x9D6986B2C94D16FD
void _INCLUDE_INTERACTION(int interaction);
```

## Parameters
* **interaction**:

## Research
```json
{
 "rva": "0x04502930",
 "calls": 205,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction) -> clears bit 5 (&0xDF) of +0x8C; scripts call it, then 0x1E21, when the interaction becomes available; 0x5960 sets it. Verb invented. | third blind reading agrees: _INCLUDE_INTERACTION"
}
```
