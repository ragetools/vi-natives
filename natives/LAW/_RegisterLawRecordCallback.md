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
 "estimate_evidence": "143c1bbc0 wraps a script delegate (142b3fcf0) and adds it to callback list 0 (142b3fe10(0)); 0x2979 is the list 1 twin; shared.cs passes a method next to _REGISTER_GOAL_CONTEXT_CALLBACKS. Which event fires it is a guess."
}
```
