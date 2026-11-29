---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_GANG_HOSTILITIES

```c
// 0x8328220B8FBD3BF3
Any _GET_GANG_HOSTILITIES();
```

## Return value

## Research
```json
{
 "rva": "0x03C0ADF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "LAW::_GET_GANG_HOSTILITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> script array (140aeb590, DAT_147bd1c8c elements) of every key of the faction-record table DAT_147bd1c88/90, filled by 1453c7f30; the only caller loops it calling 0x9DE5 per key; GANG/HOSTILITY are guesses forced to sort after GALLERY and before 0xD792"
}
```
