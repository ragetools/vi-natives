---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_MEDIUM

```c
// 0x2B97DF47AF6EA711
BOOL _IS_PROTAGONIST_MODE_MEDIUM();
```

## Return value

## Research
```json
{
 "rva": "0x045037A0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_MEDIUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_1445156b0 = player manager DAT_14a94b7a8 +0x194 == 1; continues the wave-3 +0x194 reader run (0x0250 ==3 MAX < this ==1 < 0xA4C7 ==0 < 0xD91F +0x190); scripts pick dialogue value 0x2483FA5D High (0x3A423FE8) when this or 0x618C (>1) is true, else Low; the word for +0x194 is unknown"
}
```
