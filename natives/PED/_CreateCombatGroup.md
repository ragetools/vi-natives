---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_COMBAT_GROUP

```c
// 0xAAAFF85ECD474B49
void _CREATE_COMBAT_GROUP(Any* definition);
```

## Parameters
* **definition**:

## Research
```json
{
 "rva": "0x03CCFF70",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Copies a script struct (name hash f_10, radii, ints, hash array f_50) into a 200-byte engine definition and registers it in the combat-group map 0x149e40c58; scripts then use f_10 with the player ped. | third blind reading agrees: _CREATE_COMBAT_GROUP"
}
```
