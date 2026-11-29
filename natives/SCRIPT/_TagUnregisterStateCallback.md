---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_UNREGISTER_STATE_CALLBACK

```c
// 0x093061ED44F74207
void _TAG_UNREGISTER_STATE_CALLBACK();
```

## Research
```json
{
 "rva": "0x044688F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_UNREGISTER_STATE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0/0; under the script lock calls 14223cd20 = MOV RCX,[0x147453b90]; JMP 14139b230, which zeroes the object's delegate slot and frees it; 0x37CE04C68AA1A8A0(delegate) fills that slot (14223ccf0 on the same object) and 0xEC0416C84F509BFF posts on it; one call in gamemodes cleanup after stopping postfx; the noun is a guess, sorts after _TAG_UNREGISTER_SCOPE_SPAWNED_CALLBACK and before"
}
```
