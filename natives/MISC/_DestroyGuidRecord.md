---
ns: MISC
aliases: ["DESTROY_VOLUME_LOCK_REQUEST"]
confidence: rage.tools estimate low
---
## _DESTROY_GUID_RECORD

```c
// 0x527947B6825C609A
void _DESTROY_GUID_RECORD(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A805D0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_DESTROY_GUID_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "141a385b0 validates a pooled handle in DAT_14a922ec8, resolves its 16-byte key and removes the matching entry from the hash map DAT_14a922c10; gamemodes calls it while disposing records, then drops the id from its own list. Noun guessed."
}
```
