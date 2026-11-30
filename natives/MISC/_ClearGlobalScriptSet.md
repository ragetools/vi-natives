---
ns: MISC
aliases: ["_0xA5DA8EB6B033F543"]
confidence: rage.tools estimate low
---
## _CLEAR_GLOBAL_SCRIPT_SET

```c
// 0xA5DA8EB6B033F543
void _CLEAR_GLOBAL_SCRIPT_SET(int index);
```

## Parameters
* **index**:

## Research
```json
{
 "rva": "0x044FEC60",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_GLOBAL_SCRIPT_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "If the calling script thread is valid, empties the hash set at table 0x14a9ec928[index] (marks control bytes 0x80) and releases every element"
}
```
