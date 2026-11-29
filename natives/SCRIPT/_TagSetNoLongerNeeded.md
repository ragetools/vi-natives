---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SET_NO_LONGER_NEEDED

```c
// 0x0FEAC5B8054E4D49
void _TAG_SET_NO_LONGER_NEEDED(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044684C0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_SET_NO_LONGER_NEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag) -> 14446f710 -> 142a0a240 resolves the tag id (+0x13058), finds the record (140ee3110) and sets record flag 0x10 (14299d3e0, bit set at +0x38); called in mission cleanup; flag meaning unread"
}
```
