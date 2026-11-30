---
ns: LAW
aliases: ["_SET_WANTED_ACTIVE_FLAG"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_WANTED_SUPPRESSION_BLOCKED

```c
// 0xC2F0F59F0FE34DE2
void _SET_WANTED_SUPPRESSION_BLOCKED(int incidentId, BOOL toggle);
```

## Parameters
* **incidentId**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E91A00",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Sets bit 32 of incident flags +0xb240; enabling it below response level 3 clears the suppression bit via 14595d420 (shared with _SET_WANTED_SUPPRESSED), which itself refuses to suppress while bit 32 is set below level 3. | adjudicated (B)"
}
```
