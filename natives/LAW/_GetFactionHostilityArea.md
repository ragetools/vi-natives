---
ns: LAW
aliases: ["_GET_FACTION_HOSTILITY_LEVEL"]
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_AREA

```c
// 0x29D25E8CEB64B77F
int _GET_FACTION_HOSTILITY_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0AB80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_HOSTILITY_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f9d0: dword +0xc of the record in table 0x147bd1c88 (lookup 142ace170). Called with \"finalchapter\" and 0x15EC0179; scripts switch on area-like hashes (int_plnsh, mtl_pain)."
}
```
