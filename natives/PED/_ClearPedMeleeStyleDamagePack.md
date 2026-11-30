---
ns: PED
aliases: ["_CLEAR_PED_MELEE_MOVE_FLAGS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_PED_MELEE_STYLE_DAMAGE_PACK

```c
// 0x30C33E1C061B4932
void _CLEAR_PED_MELEE_STYLE_DAMAGE_PACK(Ped p0, Hash pack_hash, int flags);
```

## Parameters
* **p0**:
* **pack_hash**:
* **flags**:

## Research
```json
{
 "rva": "0x04BC8090",
 "calls": 48,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Calls the engine fn shared with _CLEAR_PED_SPECIFIC_DAMAGE_PACK on the ped's brawling-style component with a hash and (flags&0x1b)|4. Script passes constant hashes with 1 or 18. | third blind reading agrees: _CLEAR_PED_MELEE_DAMAGE_PACK"
}
```
