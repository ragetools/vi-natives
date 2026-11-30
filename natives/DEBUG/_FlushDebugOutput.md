---
ns: DEBUG
aliases: ["_0x32BABBB5B1BD35A4"]
confidence: rage.tools estimate low
---
## _FLUSH_DEBUG_OUTPUT

```c
// 0x32BABBB5B1BD35A4
void _FLUSH_DEBUG_OUTPUT();
```

## Research
```json
{
 "rva": "0x03CCFB50",
 "calls": 0,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "DEBUG::_FLUSH_DEBUG_OUTPUT",
 "estimate_confidence": "low",
 "estimate_evidence": "Under the print lock, resets the debug print stream 0x147450d20: frees its buffer, zeroes lengths and closes its file handle via vtable+0x88; same stream the PRINT* natives write"
}
```
