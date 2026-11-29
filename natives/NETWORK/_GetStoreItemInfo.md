---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_STORE_ITEM_INFO

```c
// 0x30B2B1F2CA2DFA11
BOOL _GET_STORE_ITEM_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C13C60",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_STORE_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, struct*) -> bool: 144c1edc0: 1440ebad0(&DAT_14aad5e08 online manager, hash, tmp) fills four strings and floats (-1 defaults), 144c1eed0 copies them to the script struct; gamemodes looks items up by a hash at +92 of a record of type 0x52B6B041; same manager as 0x895D/0xC314; must sort before wave-3 _GET_STORED_ENTITIES_OF_ENTITY (STORE_ < STORED); noun a guess"
}
```
