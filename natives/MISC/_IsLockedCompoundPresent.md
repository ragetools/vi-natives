---
ns: MISC
aliases: ["_IS_LOCAL_PLAYER_CONTROL_ON"]
confidence: rage.tools estimate low
---
## _IS_LOCKED_COMPOUND_PRESENT

```c
// 0x9F09554B2B2A8CCD
BOOL _IS_LOCKED_COMPOUND_PRESENT();
```

## Return value

## Research
```json
{
 "rva": "0x03C0ECD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_LOCKED_COMPOUND_PRESENT",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> walks every occupied slot of the compound table (DAT_147bd1c80, 0xa0-byte records) and returns true at the first record whose byte +8 has bit 0 set. Callers (de)activate goal context 0xCF9DEF17 only when false. Noun a guess."
}
```
