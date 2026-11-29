---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IDS_OF_REGISTERED_HASHES

```c
// 0x3CE405F3E671A847
void _GET_IDS_OF_REGISTERED_HASHES(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0AEB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_GET_IDS_OF_REGISTERED_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&list) void: 142afe8d0 copies every key of the hash set at DAT_14aae3b70+0x24/+0x28 into the script list (grown via 140aeb590); 0x81CF tests membership in the set at +0x30/+0x38 of the same object; what the set holds is unread"
}
```
