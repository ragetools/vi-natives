---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_LABEL

```c
// 0x31CF9DDB420738AB
Any _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_LABEL(int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044666E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (label, list, scope) -> managed array: 144476a40 iterates the list in scope (142a1d810) and keeps tags for which 142a1d660(tag, scope, label) (core of 0xE5E8/0xF0F5) holds; the caller passes scope 0xE4DF46D5 = joaat(\"Default\"); X_SUFFIX before X (0x7A72)"
}
```
