---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _UNREGISTER_AUDIO_BANK_REQUEST

```c
// 0x8B892584415E06FD
void _UNREGISTER_AUDIO_BANK_REQUEST(Hash requestHash);
```

## Parameters
* **requestHash**:

## Research
```json
{
 "rva": "0x04BFA8C0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash): unless flag DAT_147eff158 is set, erases the entry from hash map DAT_147efe930/938 and frees its 0x20 block (145abce50); scripts call it at cleanup, then 8F6C with the callback; the bank noun is guessed | blind second reading: _UNREGISTER_AUDIO_BANK"
}
```
