---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_SWITCH_DISABLED"]
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_RELATIONSHIP_LEVEL_SUPPRESSED

```c
// 0xD91F18C8268DCF73
BOOL _IS_PROTAGONIST_RELATIONSHIP_LEVEL_SUPPRESSED();
```

## Return value

## Research
```json
{
 "rva": "0x04503840",
 "calls": 29,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_RELATIONSHIP_LEVEL_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "returns manager DAT_14a94b7a8 byte +0x190 (+0x191 is 0x7FDE); scripts pick Low dialogue when set and refuse partner activities when true"
}
```
