---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_RECORD_FOR_LOCATION

```c
// 0x50C39669FE3B360B
BOOL _TRY_GET_RECORD_FOR_LOCATION(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A96900",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_RECORD_FOR_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location id, byte, &int) -> bool: 142b2f610 hashes (id<<16 OR byte + 0x200) into the locked map DAT_147bd6130/38 and writes the entry's first int; the caller sets location flag 17 (0xF704) when it is found and clears it (0xC663) when not; noun guessed"
}
```
