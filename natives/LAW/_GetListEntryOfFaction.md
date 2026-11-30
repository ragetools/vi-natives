---
ns: LAW
aliases: ["_GET_LIST_ENTRY_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_LIST_ENTRY_OF_FACTION

```c
// 0x6A19993CF58EAD74
BOOL _GET_LIST_ENTRY_OF_FACTION(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0B800",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_GET_LIST_ENTRY_OF_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "142afc2c0 scans the 28-byte list of the record for the faction hash (scripts substitute Hash(\"criminal\") after LAW._IS_FACTION_OF_TYPE) for the key, copies the entry out and returns true when found; callers read fields +4/+0xC/+0x14."
}
```
