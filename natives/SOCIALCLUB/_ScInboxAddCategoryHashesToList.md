---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_ADD_CATEGORY_HASHES_TO_LIST

```c
// 0x3A790A69AA5B1055
void _SC_INBOX_ADD_CATEGORY_HASHES_TO_LIST(unsigned int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16500",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SOCIALCLUB::_SC_INBOX_ADD_CATEGORY_HASHES_TO_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash, HashString[]*) -> appends fixed category hashes per feed: 0x88DA788A -> {0xef518408, 0x393c17f4, 0x52fd4b76, \"gifts\", 0xddb61dde}, 0xF10E895C -> {\"specialedition\", ...}; the script builds one query per category; the SC_INBOX word is inferred from the message fields title/body/button/footer and sorts between ROTATE_OBJECT and SET_ACTIVATE_"
}
```
