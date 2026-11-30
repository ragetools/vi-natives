---
ns: PED
aliases: ["_CREATE_AI_GROUP"]
confidence: rage.tools estimate low
---
## _CREATE_EMPTY_AI_GROUP

```c
// 0x9E922CE01563A2C8
Entity _CREATE_EMPTY_AI_GROUP();
```

## Return value

## Research
```json
{
 "rva": "0x04BF3240",
 "calls": 433,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PED::_CREATE_EMPTY_AI_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Allocates a 0x1F0 object from its pool, constructs it, registers it with the running script and returns a 2-cell handle; scripts then add PLAYER_PED_ID at index 0 (0x4ADB) and reset section 0 (0xBD6E)."
}
```
