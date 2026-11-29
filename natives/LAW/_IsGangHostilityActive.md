---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_GANG_HOSTILITY_ACTIVE

```c
// 0xFB1B5082EDF64AA7
BOOL _IS_GANG_HOSTILITY_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0EC70",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_IS_GANG_HOSTILITY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash) -> byte +0 of the faction record (142afc390 via 142ace180), set to 1 by 0xC6C58556 (event 0) and cleared by 0x22F9; tested with \"san4san\" 0x4BB8431D, 0x9386EA4C and 0x15EC0179 in gang scripts; same record as 0x6FE0/0x9DE5"
}
```
