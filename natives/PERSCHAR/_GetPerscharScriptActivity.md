---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_SCRIPT_ACTIVITY

```c
// 0x383FE10E9DA2DA5C
int _GET_PERSCHAR_SCRIPT_ACTIVITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE180",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_PERSCHAR_SCRIPT_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> record +0x1c, the hash 0x6878AF0098D7DBAE writes (FUN_141c3a180, which also resolves it through registry DAT_14763b230 into +0x128); scripts read it, and if it differs call _RESET_PERSCHAR_SCHEDULE then 0x6878AF(pc, wanted); noun unknown, must sort after GET_PERSCHAR_SCHEDULE"
}
```
