---
ns: PERSCHAR
aliases: ["_DOES_PLAYER_DIRT_RECORD_EXIST"]
confidence: rage.tools estimate low
---
## _DOES_PERSCHAR_RECORD_HAVE_FLAG

```c
// 0xB92BEDE7C6CCDCA1
BOOL _DOES_PERSCHAR_RECORD_HAVE_FLAG(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E83E70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_DOES_PERSCHAR_RECORD_HAVE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "binary-searches perschar table 0x1478aba10 by hash and returns byte +0x40 of the 0x948-byte record (false when absent); one gamemodes call guards further work on it"
}
```
