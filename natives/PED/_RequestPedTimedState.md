---
ns: PED
aliases: ["_REQUEST_PED_VOICE_CONTEXT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_PED_TIMED_STATE

```c
// 0x06CF752F2E7B4B9C
void _REQUEST_PED_TIMED_STATE(Ped p0, Hash state_hash, int duration);
```

## Parameters
* **p0**:
* **state_hash**:
* **duration**:

## Research
```json
{
 "rva": "0x04BF8120",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Ped plus a 3-field struct (two hashes and ms 5000/10000); always the player, adjacent to DISABLE_PED_PAIN_AUDIO / STOP_PED_SPEAKING in hold-up and carjack scenes. | third blind reading agrees: _REQUEST_PED_TIMED_STATE"
}
```
