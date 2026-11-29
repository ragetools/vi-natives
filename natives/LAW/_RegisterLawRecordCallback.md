---
ns: LAW
confidence: rage.tools estimate low
---
## _REGISTER_LAW_RECORD_CALLBACK

```c
// 0xCF65B110D1B61FD3
void _REGISTER_LAW_RECORD_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B220",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_REGISTER_LAW_RECORD_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate): 143c1bbc0 -> 142b41780(0, delegate) adds a callback to list 0 of manager 0x147bdbb98; 0x2979 registers list 1 (142b41780(1)); 0xC97E/0x931F remove them (142b40870(0/1)); the callback gets {entity, ..., kind +28, bool} (kind 0 add/remove entity, kind 1 with an int); event domain inferred from the law run it sits in"
}
```
