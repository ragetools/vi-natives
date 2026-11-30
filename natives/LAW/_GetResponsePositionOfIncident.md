---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_RESPONSE_POSITION_OF_INCIDENT

```c
// 0xB64F9880642AC1D1
BOOL _GET_RESPONSE_POSITION_OF_INCIDENT(int p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E87680",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_GET_RESPONSE_POSITION_OF_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "finds the record with id at +0x2c2c, unless arg3 rejects it when vfunc +0x88 is true, walks its handle list for an entry of type 7 and writes that object's position (+0x7f0) to the Vector3 out; armoured truck heist gates on it."
}
```
