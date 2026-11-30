---
ns: MISC
aliases: ["_GET_IDS_OF_REGISTERED_HASHES"]
confidence: rage.tools estimate low
---
## _GET_ID_RECORD_LIST

```c
// 0x3CE405F3E671A847
void _GET_ID_RECORD_LIST(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0AEB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_GET_ID_RECORD_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f640: converts each 0x90-byte entry at singleton 0x14aae3b70 +0x28 (count +0x24) via 142afc5f0 into a struct and appends it to the script array; shared.cs iterates the 14-cell structs."
}
```
