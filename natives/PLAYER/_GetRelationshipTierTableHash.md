---
ns: PLAYER
aliases: ["GET_ZONE_PLAYER_IS_IN"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_TABLE_HASH

```c
// 0x1686F04F5757B0FB
int _GET_RELATIONSHIP_TIER_TABLE_HASH();
```

## Return value

## Research
```json
{
 "rva": "0x04501BF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_TABLE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> first dword of the record manager root (0 when absent); shared.cs interface Method_5 returns it, next to 0x77F6 (Method_6). Noun follows the earlier resource-item guesses for this manager."
}
```
