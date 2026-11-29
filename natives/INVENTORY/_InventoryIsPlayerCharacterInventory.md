---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_IS_PLAYER_CHARACTER_INVENTORY

```c
// 0x4C1CEDAD1A068D83
BOOL _INVENTORY_IS_PLAYER_CHARACTER_INVENTORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8ABD0",
 "calls": 178,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_PLAYER_CHARACTER_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> bool: FUN_1420a0cf0 tests id in 0xC0000006..0xC0000008; scripts pass Method_55(perschar data) and branch to player_lucia/player_jason perschar lookups; nothing names the id range; RDR2 INVENTORY_IS_USING_BACKUP_INVENTORY fits the bracket but its use (inventory of PLAYER_PED_ID) does not match; unchanged from the first pass"
}
```
