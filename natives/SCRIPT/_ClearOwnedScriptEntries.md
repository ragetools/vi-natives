---
ns: SCRIPT
aliases: ["_CLEAR_LOCATION_SLOT_ENTITIES"]
confidence: rage.tools estimate low
---
## _CLEAR_OWNED_SCRIPT_ENTRIES

```c
// 0x42E6BD7968107E3E
void _CLEAR_OWNED_SCRIPT_ENTRIES();
```

## Research
```json
{
 "rva": "0x03CCE330",
 "calls": 26,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_CLEAR_OWNED_SCRIPT_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "14208e070 takes the running script's thread id and 1418e8a00 removes every 12-byte entry of the list 0x1492dfad0 owned by it, releasing each (14066f280(a, b, 0)). Scripts call it on state transitions."
}
```
