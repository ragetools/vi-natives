---
ns: PLAYER
aliases: ["GET_ZONE_POPULATION_TYPE"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_TABLE_INDEX

```c
// 0x77F6F7E56E58787C
int _GET_RELATIONSHIP_TIER_TABLE_INDEX();
```

## Return value

## Research
```json
{
 "rva": "0x04501C50",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_TABLE_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> second dword (+4) of the same manager root, -1 when absent; shared.cs Method_6 beside 0x1686 (Method_5). Index/version reading is a guess."
}
```
