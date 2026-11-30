---
ns: PED
aliases: ["_UNEQUIP_PED_ITEM"]
confidence: rage.tools estimate low
---
## _UNREGISTER_PED_HASH_ENTRY

```c
// 0xA695E3A53E47CFC5
void _UNREGISTER_PED_HASH_ENTRY(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC9D0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_UNREGISTER_PED_HASH_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdda40 resolves the ped and, under a lock, looks the ped up in a global hash map (DAT_147895a48) to drop the entry for the hash. Called on perschar peds with 0x434A7C24/0x226E7B4B when script timers stop."
}
```
