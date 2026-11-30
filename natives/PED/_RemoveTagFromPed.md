---
ns: PED
aliases: ["_RESET_PED_AUDIO_LINK"]
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_TAG_FROM_PED

```c
// 0x134DBE063DED7CF7
void _REMOVE_TAG_FROM_PED(Ped p0, Hash tag);
```

## Parameters
* **p0**:
* **tag**:

## Research
```json
{
 "rva": "0x04BF8080",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "ped component (+0x9c) list of 0x2c-byte entries: removes the entry keyed by hash and marks the ped for update (+0x188); scripts pass 0x62F33665, the hash 0x8E9AFE80 adds, during cleanup; noun guessed | blind second reading: _REMOVE_TAG_FROM_PED"
}
```
