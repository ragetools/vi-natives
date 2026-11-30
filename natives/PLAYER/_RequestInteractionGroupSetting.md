---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_INTERACTION_GROUP_SETTING

```c
// 0xF0A78BF97A818BD1
void _REQUEST_INTERACTION_GROUP_SETTING(int group, Hash setting);
```

## Parameters
* **group**:
* **setting**:

## Research
```json
{
 "rva": "0x04505870",
 "calls": 59,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(group, hash): resolves the interaction group, validates the hash in sorted table 0x148efdb28 and queues {group, hash, 1} on interaction library +0x72A0; scripts pass 0xB205F094 etc. after 0x476D/0xCD4E on the same group | third blind reading agrees: _REQUEST_INTERACTION_GROUP_FILTER"
}
```
