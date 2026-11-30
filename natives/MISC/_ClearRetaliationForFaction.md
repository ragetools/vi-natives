---
ns: MISC
aliases: ["_CLEAR_FACTION_RETALIATION"]
confidence: rage.tools estimate low
---
## _CLEAR_RETALIATION_FOR_FACTION

```c
// 0x22F9E65651D3EEE8
void _CLEAR_RETALIATION_FOR_FACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C064D0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_RETALIATION_FOR_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction hash): zeroes +4/+8/+0xc of the faction's compound-manager record when set and posts event 0x228(1, faction). Driveby and vehicle hit-squad scripts call it with \"san4san\"/0x15EC0179 when the attack ends."
}
```
