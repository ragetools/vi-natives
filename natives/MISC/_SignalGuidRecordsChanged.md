---
ns: MISC
confidence: rage.tools estimate low
---
## _SIGNAL_GUID_RECORDS_CHANGED

```c
// 0x6333D8C15BF7E81A
void _SIGNAL_GUID_RECORDS_CHANGED();
```

## Research
```json
{
 "rva": "0x04A95620",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_SIGNAL_GUID_RECORDS_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "No arguments: rebuilds a condition context, then walks the records of a global list and looks each GUID up in a GUID hash map, updating matching entries; called from gamemodes on a flag 0x00100000 event."
}
```
