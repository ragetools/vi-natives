---
ns: MAP
confidence: rage.tools estimate low
---
## _UNLOCK_POI_FOR_CHARACTER

```c
// 0x05A39E4AC2EB3F37
BOOL _UNLOCK_POI_FOR_CHARACTER(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92E70",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_UNLOCK_POI_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, character or 0) -> bool: FUN_143e94330 walks the map DAT_1498f8030 (all entries when 0); scripts pass ids from 0x19AE747E(coords, 20.0, 0xE347EC05) and 0; operation unread (long function); same manager as 0x3F78; before _UNPAUSE_SCRIPT_TIMER"
}
```
