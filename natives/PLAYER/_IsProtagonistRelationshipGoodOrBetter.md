---
ns: PLAYER
aliases: ["_IS_PROTAGONIST_MODE_ELEVATED"]
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_RELATIONSHIP_GOOD_OR_BETTER

```c
// 0x40077D8A2516D4DC
BOOL _IS_PROTAGONIST_RELATIONSHIP_GOOD_OR_BETTER();
```

## Return value

## Research
```json
{
 "rva": "0x04503610",
 "calls": 33,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_RELATIONSHIP_GOOD_OR_BETTER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144515710 = manager +0x194 > 1 (helper shared with 0x618C); scripts set dialogue variable 0x2483FA5D to High when true"
}
```
