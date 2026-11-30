---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _GET_AMMO_TYPES_FOR_WEAPON_ITEM

```c
// 0xCAFAF0FE05C5742D
BOOL _GET_AMMO_TYPES_FOR_WEAPON_ITEM(Hash itemHash, Any* outAmmoTypes);
```

## Parameters
* **itemHash**:
* **outAmmoTypes**:

## Return value

## Research
```json
{
 "rva": "0x04A81DB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Binary-searches the item table DAT_14aae38b8 for the hash (+0x20 key, +0x19 valid), takes its weapon info and copies the hashes (+0x28 -> +0x20) of its ammo list (+0x110, count +0x118) into the out array; returns true when found. | blind second reading: _GET_AMMO_TYPES_FOR_WEAPON"
}
```
