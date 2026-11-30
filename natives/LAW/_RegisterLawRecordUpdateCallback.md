---
ns: LAW
aliases: ["CLEAR_SCRIPT_GLOBAL_DATA_POINTER"]
confidence: rage.tools estimate low
---
## _REGISTER_LAW_RECORD_UPDATE_CALLBACK

```c
// 0x2979BE146454AA8E
void _REGISTER_LAW_RECORD_UPDATE_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B270",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_REGISTER_LAW_RECORD_UPDATE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1bbb0: the same delegate wrap as 0xCF65 (142b3fcf0) but adds it to callback list 1 (142b3fe10(1)); one shared.cs call passes a method. Twin of 0xCF65, the event a guess."
}
```
