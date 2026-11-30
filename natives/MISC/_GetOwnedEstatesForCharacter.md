---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_OWNED_ESTATES_FOR_CHARACTER

```c
// 0xAEC2F0891F05374F
Any _GET_OWNED_ESTATES_FOR_CHARACTER(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445E570",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_OWNED_ESTATES_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "(kind&0x1f, character hash or 0, bool)->script array (type 0xfb9ed3d410edb0d9) filled by 1415b2b10; scripts pass 1 and _GET_PLAYER_CHARACTER_HASH, then feed each hash to 0BBF/34F8 property info; nouns guessed"
}
```
