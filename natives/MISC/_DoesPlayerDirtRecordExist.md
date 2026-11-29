---
ns: MISC
confidence: rage.tools estimate low
---
## _DOES_PLAYER_DIRT_RECORD_EXIST

```c
// 0xB92BEDE7C6CCDCA1
BOOL _DOES_PLAYER_DIRT_RECORD_EXIST(int p0);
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
 "estimate": "MISC::_DOES_PLAYER_DIRT_RECORD_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1427c8d20 binary-searches player-character table DAT_1478aba10 by arg hash and returns byte +0x40 of the 0x948 record; meaning of +0x40 unknown; after DOES_OUTFIT_EXIST"
}
```
