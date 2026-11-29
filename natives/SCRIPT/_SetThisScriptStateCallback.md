---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_THIS_SCRIPT_STATE_CALLBACK

```c
// 0xE45695FB6E92CCDA
void _SET_THIS_SCRIPT_STATE_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03DDF210",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_THIS_SCRIPT_STATE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate): marks the heap object (0x14abce178 range) and 0x143ddf950 unregisters the thread previous subscription (thread +0x2b4 via 0x140c18c80 on TLS +0x1470 +0x1588) and registers the delegate; scripts pass a delegate whose body reads 0x720E1FEEB8C2F549() & 3, and 0 to clear; no bracket"
}
```
