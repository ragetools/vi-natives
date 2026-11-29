---
ns: MISC
confidence: rage.tools estimate low
---
## _QUERY_DATA_ITEM_DISCOVERABLE_KEYS

```c
// 0xB330F335BBABBCF7
Any _QUERY_DATA_ITEM_DISCOVERABLE_KEYS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045045D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_QUERY_DATA_ITEM_DISCOVERABLE_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> array: FUN_144514a20 finds the record in map DAT_149e2ff18 (FUN_1401a3430, the map wave 3's 0xD4CB _QUERY_DATA_ITEM_HAS_TAG reads) and returns a new script array of (i64, int) pairs from it; scripts feed the pairs to 0xF7C6/0xB18B and later 0x9852/0xEEDC, the discoverables manager's lists; noun follows 0xD4CB"
}
```
