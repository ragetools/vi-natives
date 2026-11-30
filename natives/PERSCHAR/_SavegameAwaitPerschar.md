---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-medium
---
## _SAVEGAME_AWAIT_PERSCHAR

```c
// 0xB776F68AB1521E6B
Any _SAVEGAME_AWAIT_PERSCHAR(int characterHash, int timeoutMs, Any cancellationToken, int callerLine);
```

## Parameters
* **characterHash**:
* **timeoutMs**:
* **cancellationToken**:
* **callerLine**:

## Return value

## Research
```json
{
 "rva": "0x04461C60",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Async Task native: queues a waiter with a timeout (param + game time) completed when the perschar record of the hash is flagged loaded (the +0x28 byte 0x81AE reads); scripts await it with 5000 ms after repositioning a perschar ped",
 "estimate": "PERSCHAR::_SAVEGAME_AWAIT_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, timeout ms 5000/10000, cancellation token, caller line) -> Task: completed at once when perschar record +0x28 is set (141c69b70 over table 1478aba10, 0x948-byte records), else queues an entry (149dd7bb8, 0x28 bytes, deadline = timeout + 14a943768) polled by 14447f3c0 until the flag or the deadline; scripts await Task.get_IsCompleted; SAVEGAME word invented, forced "
}
```
